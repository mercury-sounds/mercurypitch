# Independent check of the muxed audio's offset against the mix WAV.
# Decodes the whole of both into memory (mono, 48 kHz) and cross-correlates
# 4-second windows at six times; reports the lag in samples (positive: the
# film's sound is later than the WAV).
import subprocess, sys, numpy as np
def dec(path):
    raw = subprocess.run(['ffmpeg','-v','error','-i',path,'-map','0:a:0','-ac','1','-ar','48000','-f','f32le','-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32)
film, wav = dec(sys.argv[1]), dec(sys.argv[2])
print(f'film {len(film)} samples, wav {len(wav)} samples')
SR, W, M = 48000, 4*48000, 4800
for t in (30, 100, 200, 300, 420, 540):
    a = wav[int(t*SR):int(t*SR)+W].astype(np.float64)
    b = film[int(t*SR)-M:int(t*SR)+W+M].astype(np.float64)
    n = 1 << int(np.ceil(np.log2(len(a)+len(b))))
    c = np.fft.irfft(np.fft.rfft(b, n) * np.conj(np.fft.rfft(a, n)), n)[:2*M+1]
    k = int(np.argmax(c)); lag = k - M
    seg = b[k:k+W]; r = float(np.dot(a, seg)/np.sqrt(np.dot(a,a)*np.dot(seg,seg)+1e-12))
    print(f'{t:6.1f} s: lag {lag:+d} samples ({lag/48:.3f} ms), r={r:.4f}')
