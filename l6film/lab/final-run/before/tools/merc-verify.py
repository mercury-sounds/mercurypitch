"""Check that every pass and chunk the shot files call for is rendered, whole and decodable.

  python3 -I tools/merc-verify.py           every chunk of every shot file; writes merc/review/verify.md
  python3 -I tools/merc-verify.py --quick   the files, sidecars, pin and ffprobe only (no full decode);
                                            prints, and leaves merc/review/verify.md as it is

New for Lesson 6 (tools/CHANGES.md). For each chunk of each shot file in merc/shots/ (or the whole
pass, for a pass without chunks) it checks, and fails the chunk on any miss:
  - the WebM and its sidecar exist (assets/merc/<out>-merc.webm and .json), with no .part left over,
    and both are newer than the shot file and the bundle (what tools/merc-queue.py calls done);
  - the sidecar is the chunk's: pass, chunk, from, to, frames (to - from + 1), fps, filmStart, size,
    drawn (three quarters of size), one root a frame, and the pin (Chromium build 1243, Playwright
    1.63.0, the bundle's sha256 as assets/merc-lib/BUILD.json gives it, built at b5ddaf2d7);
  - ffprobe: VP9, the drawn square, the tag alpha_mode=1 (trap 2), the pass's frame rate;
  - the whole WebM decodes with libvpx-vp9 (alpha kept) with nothing on ffmpeg's error log, to
    exactly `frames` frames, each with transparent corners (trap 2) and a body (pixels at alpha 128
    or more), and no run of identical frames longer than RUN_MAX (the hosts always breathe);
  - its dumped frames (merc/lab/dump/<out>-f<frame>.rgba, the first and last three a chunk shares
    with its neighbours) sit where the WebM has them: on the pixels that tell two dumped frames
    apart (more than 8 levels between them), each decoded frame is nearer its own dump than the
    other's, so no frame was dropped or doubled before the last three.
Run it through the heavy helper (it decodes every pass). It writes merc/review/verify.md and exits 1
on any failure. It leaves no __pycache__ in tools/.
"""
import glob
import hashlib
import json
import os
import subprocess
import sys

sys.dont_write_bytecode = True

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MERC = os.path.join(ROOT, 'assets', 'merc')
DUMP = os.path.join(ROOT, 'merc', 'lab', 'dump')
BUILD = json.load(open(os.path.join(ROOT, 'assets', 'merc-lib', 'BUILD.json')))
PIN = {'commit': 'b5ddaf2d7', 'playwright': '1.63.0', 'chromium': '/chromium-1243/'}
RUN_MAX = 3          # identical frames in a row allowed (a 30 fps pass never holds a pixel-still pose)
BODY_MIN = 2000      # pixels at alpha 128 or more: a 225 px idle body has about 9,000
QUICK = '--quick' in sys.argv


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


def probe(webm):
    out = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                          'stream=codec_name,width,height,r_frame_rate:stream_tags=alpha_mode:format=duration',
                          '-of', 'json', webm], capture_output=True, text=True)
    return json.loads(out.stdout or '{}'), out.stderr.strip()


def decode(webm, w, h):
    """Every frame, as (count, corner alphas max, body pixels min, longest identical run, {k: frame})
    keeping only the frames asked for in KEEP; and ffmpeg's error log."""
    p = subprocess.Popen(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-c:v', 'libvpx-vp9', '-i', webm,
                          '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    n = w * h * 4
    count, corner, body_min, run, best, last, kept = 0, 0, 10 ** 9, 1, 1, None, {}
    empty = []
    while True:
        raw = p.stdout.read(n)
        if len(raw) < n:
            tail = len(raw)
            break
        a = np.frombuffer(raw, np.uint8).reshape(h, w, 4)
        corner = max(corner, int(a[0, 0, 3]), int(a[0, -1, 3]), int(a[-1, 0, 3]), int(a[-1, -1, 3]))
        b = int((a[..., 3] >= 128).sum())
        if b < BODY_MIN:
            empty.append(count)
        body_min = min(body_min, b)
        hsh = hashlib.md5(raw).digest()
        run = run + 1 if hsh == last else 1
        best = max(best, run)
        last = hsh
        if count in KEEP:
            kept[count] = a.astype(np.int16)
        count += 1
    err = p.stderr.read().decode().strip()
    p.wait()
    return {'frames': count, 'tail': tail, 'corner': corner, 'body_min': body_min, 'empty': empty,
            'run': best, 'kept': kept, 'err': err, 'rc': p.returncode}


KEEP = set()


def main():
    rows, bad = [], 0
    bundles = {v: os.path.join(ROOT, 'assets', 'merc-lib', f'merc-{v}.js') for v in ('blue', 'orange')}
    for v, path in bundles.items():
        if sha(path) != BUILD['bundles'][f'merc-{v}.js']['sha256']:
            print(f'merc-{v}.js does not match BUILD.json', file=sys.stderr)
            bad += 1
    shots = [json.load(open(p)) | {'_path': p} for p in sorted(glob.glob(os.path.join(ROOT, 'merc', 'shots', '*.json')))]
    total_frames = 0
    for shot in sorted(shots, key=lambda s: (s['filmStart'], s['id'])):
        fps = shot['fps']
        N = round(shot['duration'] * fps)
        parts = shot.get('chunks') or [{'id': shot['id'], 'scene': None, 'from': 0, 'to': N - 1, 'size': shot['size']}]
        for c in parts:
            probs = []
            n = c['to'] - c['from'] + 1
            drawn = round(c['size'] * 0.75)
            webm, side_p = (os.path.join(MERC, c['id'] + '-merc.' + x) for x in ('webm', 'json'))
            if os.path.exists(os.path.join(MERC, c['id'] + '-merc.part.webm')):
                probs.append('a .part file is left over')
            if not (os.path.exists(webm) and os.path.exists(side_p)):
                rows.append((shot['id'], c, n, None, ['not rendered']))
                bad += 1
                continue
            t = min(os.path.getmtime(webm), os.path.getmtime(side_p))
            if not (t > os.path.getmtime(shot['_path']) and t > os.path.getmtime(bundles[shot['variant']])):
                probs.append('older than its shot file or the bundle')
            s = json.load(open(side_p))
            want = {'pass': shot['id'], 'chunk': c['id'] if shot.get('chunks') else None, 'from': c['from'], 'to': c['to'],
                    'frames': n, 'fps': fps, 'size': c['size'], 'drawn': [drawn, drawn]}
            for k, v in want.items():
                if s.get(k) != v:
                    probs.append(f'sidecar {k} {s.get(k)!r}, the shot says {v!r}')
            if abs((s.get('filmStart') or 0) - shot['filmStart']) > 1e-6:
                probs.append(f"sidecar filmStart {s.get('filmStart')}, the shot says {shot['filmStart']}")
            if len(s.get('root') or []) != n or any(r is None for r in s.get('root') or []):
                probs.append(f"{len(s.get('root') or [])} roots for {n} frames")
            pin = s.get('pin', {})
            bname = f"merc-{shot['variant']}.js"
            if PIN['chromium'] not in pin.get('chromiumPath', '') or pin.get('playwright') != PIN['playwright'] \
                    or pin.get('sha256') != BUILD['bundles'][bname]['sha256'] or pin.get('built') != PIN['commit'] \
                    or pin.get('bundle') != bname or pin.get('unpinned'):
                probs.append(f'pin {pin}')
            pr, perr = probe(webm)
            st = (pr.get('streams') or [{}])[0]
            if perr:
                probs.append('ffprobe: ' + perr.splitlines()[0])
            if st.get('codec_name') != 'vp9' or st.get('width') != drawn or st.get('height') != drawn:
                probs.append(f"stream {st.get('codec_name')} {st.get('width')}x{st.get('height')}")
            if (st.get('tags') or {}).get('alpha_mode') != '1':
                probs.append('no alpha_mode=1 tag')
            if st.get('r_frame_rate') != f'{fps}/1':
                probs.append(f"frame rate {st.get('r_frame_rate')}")
            info = {'size': os.path.getsize(webm), 'ms': s.get('msPerFrame'), 'sec': s.get('renderSeconds'),
                    'crescent': s.get('crescentFixed'), 'dur': float((pr.get('format') or {}).get('duration') or 0)}
            if not QUICK:
                dumps = {}
                for f in range(c['from'], c['to'] + 1):
                    dp = os.path.join(DUMP, f"{c['id']}-f{f}.rgba")
                    if os.path.exists(dp):
                        dumps[f - c['from']] = np.frombuffer(open(dp, 'rb').read(), np.uint8).reshape(drawn, drawn, 4).astype(np.int16)
                KEEP.clear()
                KEEP.update(dumps)
                d = decode(webm, drawn, drawn)
                info.update(d)
                if d['rc'] or d['err']:
                    probs.append(f"ffmpeg exit {d['rc']}: {d['err'][:120]}")
                if d['frames'] != n or d['tail']:
                    probs.append(f"decoded {d['frames']} frames (+{d['tail']} bytes), the range has {n}")
                if d['corner']:
                    probs.append(f"corners not transparent (alpha {d['corner']})")
                if d['empty']:
                    probs.append(f"{len(d['empty'])} frames without a body, first {d['empty'][:5]}")
                if d['run'] > RUN_MAX:
                    probs.append(f"{d['run']} identical frames in a row")
                # Each dumped frame k against the decoded frame k: the coding error (about 1.6 levels on
                # average) is far larger than one frame's change (0.1), so the test is made on the pixels
                # that tell two dumped frames apart: decoded k must be nearer dump k than dump j there,
                # for every other dumped frame j beside it (the first three, or the last three).
                place, worst = [], 0.0
                for k, ref in sorted(dumps.items()):
                    dk = d['kept'].get(k)
                    if dk is None:
                        probs.append(f'frame {c["from"] + k} not decoded')
                        continue
                    place.append(float(np.abs(dk - ref).mean()))
                    for j, other in dumps.items():
                        if j == k or abs(j - k) > 2:
                            continue
                        m = np.abs(ref - other).max(axis=2) > 8
                        if m.sum() < 20:
                            continue                     # the two frames are too alike to tell apart
                        own, near = float(np.abs(dk - ref)[m].mean()), float(np.abs(dk - other)[m].mean())
                        worst = max(worst, own / near)
                        if own >= near:
                            probs.append(f'decoded frame {c["from"] + k} looks like rendered frame {c["from"] + j}')
                info['dumps'] = len(dumps)
                info['dump_err'] = max(place) if place else None
                info['dump_ratio'] = worst
                if shot.get('chunks') and len(dumps) != 6:
                    probs.append(f'{len(dumps)} dumped frames, the queue dumps 6')
            total_frames += n
            bad += bool(probs)
            rows.append((shot['id'], c, n, info, probs))
    L = ['# The passes, checked', '',
         'Generated by `tools/merc-verify.py` from the shot files (`merc/shots/`), the WebMs and sidecars in',
         '`assets/merc/` and the dumped frames in `merc/lab/dump/`. Do not edit. "Decoded" is every frame',
         'decoded with libvpx-vp9, alpha kept. "Dumps": how many of the chunk\'s first and last three frames',
         'were dumped as rendered; the largest mean difference (levels, RGBA) between one and the same',
         'frame decoded from the WebM (the coding); and, on the pixels that tell two neighbouring dumps',
         'apart, the largest ratio of a decoded frame\'s distance to its own dump over its distance to the',
         'other (under 1: each frame is where it should be).' + (' (`--quick`: no decode.)' if QUICK else ''), '',
         '| File (`assets/merc/`) | Scene | Pass frames | Frames | Decoded | Alpha, corners | Body px, least | Same in a row | Dumps | MB | ms a frame | Verdict |',
         '| --------------------- | ----- | ----------- | ------ | ------- | -------------- | -------------- | ------------- | ----- | -- | ---------- | ------- |']
    for pid, c, n, info, probs in rows:
        if info is None:
            L.append(f"| {c['id']}-merc.webm | {c['scene'] or 's01-cold-open'} | {c['from']} to {c['to']} | {n} | - | - | - | - | - | - | - | {'; '.join(probs)} |")
            continue
        dec = f"{info['frames']}" if 'frames' in info else '-'
        L.append(f"| {c['id']}-merc.webm | {c['scene'] or 's01-cold-open'} | {c['from']} to {c['to']} | {n} | {dec} | "
                 f"alpha_mode 1, {info.get('corner', '-')} | {info.get('body_min', '-')} | "
                 f"{info.get('run', '-')} | {info.get('dumps', '-')}" +
                 (f", {info['dump_err']:.2f}, {info['dump_ratio']:.2f}" if info.get('dump_err') is not None else '') +
                 f" | {info['size'] / 1e6:.2f} | {info['ms']} | {'; '.join(probs) or 'whole'} |")
    L += ['', f'{len(rows)} files, {total_frames} frames: '
          + (f'{bad} problem{"s" if bad != 1 else ""}.' if bad else 'every one rendered, whole and decodable.')]
    if not QUICK:                       # the report is the full check's only
        os.makedirs(os.path.join(ROOT, 'merc', 'review'), exist_ok=True)
        open(os.path.join(ROOT, 'merc', 'review', 'verify.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L))
    return 1 if bad else 0


if __name__ == '__main__':
    raise SystemExit(main())
