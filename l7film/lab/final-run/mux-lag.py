"""LEAD-ANSWERS 185, item 9: where a muxed film's sound sits against the WAV it was made from.

  python3 -I lab/final-run/mux-lag.py <video or audio> <wav> [t ...]

For each time t (film seconds; default six through the film), 4 s of each are decoded (ffmpeg, mono, 48 kHz, float)
and cross-correlated (FFT); the lag is where the video's sound is later than the WAV's, in samples and ms, read to a
sample. Also the sound's sample count and duration as decoded. Prints one line a time and the median.
"""
import subprocess, sys
import numpy as np

SR = 48000


def pcm(path, t0, dur):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t0:.6f}', '-t', f'{dur:.6f}', '-i', path, '-vn', '-ac', '1', '-ar', str(SR),
                        '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).astype(np.float64)


def count(path):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    return len(r.stdout) // 4


film, wav = sys.argv[1], sys.argv[2]
ts = [float(x) for x in sys.argv[3:]] or [30.0, 100.0, 200.0, 300.0, 420.0, 540.0]
lags = []
for t in ts:
    a, b = pcm(film, t, 4.0), pcm(wav, t, 4.0)
    n = min(len(a), len(b))
    a, b = a[:n] - a[:n].mean(), b[:n] - b[:n].mean()
    m = 1 << int(np.ceil(np.log2(2 * n)))
    c = np.fft.irfft(np.fft.rfft(a, m) * np.conj(np.fft.rfft(b, m)), m)
    k = int(np.argmax(c))
    lag = k if k < m // 2 else k - m
    peak = c[k] / (np.sqrt((a * a).sum() * (b * b).sum()) + 1e-12)
    lags.append(lag)
    print(f'{t:8.2f} s: the film\'s sound is {lag:+d} samples ({1000 * lag / SR:+.3f} ms) later than the WAV; correlation {peak:.4f}')
print(f'median {int(np.median(lags)):+d} samples ({1000 * np.median(lags) / SR:+.3f} ms)')
nf, nw = count(film), count(wav)
print(f'samples decoded: film {nf} ({nf / SR:.6f} s), WAV {nw} ({nw / SR:.6f} s)')
