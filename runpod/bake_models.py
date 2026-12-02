"""Pre-bake every MODEL_REGISTRY checkpoint into /models during docker build.

audio-separator's built-in download_file_if_not_exists() writes straight to the
target path with no retries, so a single mid-stream TCP reset (such as a
CloudFront IncompleteRead on an 84 MB Demucs checkpoint) fails the whole
~2.5 GB layer. This helper swaps in an atomic .part downloader with HTTP Range
resume for the image build only.
"""

from __future__ import annotations

import os
import time

import requests
from audio_separator.separator import Separator

MODEL_DIR = os.getenv("UVR_MODEL_DIR", "/models")

# Keep in sync with MODEL_REGISTRY in handler.py.
MODELS = (
    "model_bs_roformer_ep_317_sdr_12.9755.ckpt",
    "UVR-MDX-NET-Inst_HQ_3.onnx",
    "mel_band_roformer_karaoke_aufr33_viperx_sdr_10.1956.ckpt",
    "vocals_mel_band_roformer.ckpt",
    "htdemucs.yaml",
    "htdemucs_ft.yaml",
    "htdemucs_6s.yaml",
)

MAX_ATTEMPTS = 6
CHUNK_BYTES = 1024 * 1024


def _parse_content_range_total(header: str) -> int | None:
    if "/" not in header:
        return None
    tail = header.rsplit("/", 1)[-1].strip()
    return int(tail) if tail.isdigit() else None


def download_with_resume(url: str, output_path: str) -> None:
    if os.path.isfile(output_path):
        return

    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    part_path = f"{output_path}.part"
    last_error: Exception | None = None

    for attempt in range(1, MAX_ATTEMPTS + 1):
        existing = os.path.getsize(part_path) if os.path.isfile(part_path) else 0
        headers = {"Accept-Encoding": "identity"}
        if existing > 0:
            headers["Range"] = f"bytes={existing}-"

        try:
            with requests.get(
                url, headers=headers, stream=True, timeout=(30, 120)
            ) as resp:
                if resp.status_code == 416 and existing > 0:
                    total = _parse_content_range_total(
                        resp.headers.get("Content-Range", "")
                    )
                    if total is not None and existing == total:
                        os.replace(part_path, output_path)
                        return
                    os.remove(part_path)
                    continue

                if resp.status_code == 206 and existing > 0:
                    mode = "ab"
                    expected_total = _parse_content_range_total(
                        resp.headers.get("Content-Range", "")
                    )
                elif resp.status_code == 200:
                    mode = "wb"
                    cl = resp.headers.get("Content-Length", "")
                    expected_total = int(cl) if cl.isdigit() else None
                else:
                    raise RuntimeError(
                        f"Failed to download {url}: HTTP {resp.status_code}"
                    )

                with open(part_path, mode) as fh:
                    for chunk in resp.iter_content(chunk_size=CHUNK_BYTES):
                        if chunk:
                            fh.write(chunk)

            final_size = os.path.getsize(part_path)
            if (
                expected_total is not None
                and not resp.headers.get("Content-Encoding")
                and final_size < expected_total
            ):
                raise requests.exceptions.ChunkedEncodingError(
                    f"Short read on {url}: {final_size}/{expected_total} bytes"
                )
            os.replace(part_path, output_path)
            return
        except (requests.RequestException, OSError) as exc:
            last_error = exc
            got = os.path.getsize(part_path) if os.path.isfile(part_path) else 0
            print(
                f"[bake_models] attempt {attempt}/{MAX_ATTEMPTS} interrupted for "
                f"{os.path.basename(output_path)} ({got} bytes saved): {exc}",
                flush=True,
            )
            if attempt < MAX_ATTEMPTS:
                time.sleep(min(2 * attempt, 10))

    raise RuntimeError(
        f"Failed to download {url} after {MAX_ATTEMPTS} attempts: {last_error}"
    )


def main() -> None:
    os.makedirs(MODEL_DIR, exist_ok=True)
    separator = Separator(model_file_dir=MODEL_DIR)
    separator.download_file_if_not_exists = download_with_resume  # type: ignore[method-assign]
    for model_name in MODELS:
        print(f"[bake_models] baking {model_name}...", flush=True)
        separator.load_model(model_filename=model_name)
    print(f"[bake_models] all {len(MODELS)} models baked into {MODEL_DIR}", flush=True)


if __name__ == "__main__":
    main()
