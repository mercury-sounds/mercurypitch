# holdvoice.py CLIP SUMMARY.md : for every hold, the voice level (dBFS RMS) over it
import sys, subprocess, re
import numpy as np
clip, summ = sys.argv[1:]
pcm = subprocess.run(['ffmpeg','-v','error','-i',clip,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout
a = np.frombuffer(pcm, np.int16).astype(float)/32768
txt = open(summ).read().split('## Low motion')[0]
tot_talk = 0; tot = 0
for m in re.finditer(r'\| (\d+\.\d+) s \| (\d+\.\d+) s \|', txt):
    t, l = float(m.group(1)), float(m.group(2))
    seg = a[int(t*8000):int((t+l)*8000)]
    db = 20*np.log10(np.sqrt((seg**2).mean())+1e-9)
    talk = db > -40
    tot += l; tot_talk += l if talk else 0
    print(f'{t:6.2f} {l:.1f}s voice {db:6.1f} dB {"TALK" if talk else "pause"}')
print(f'total {tot:.1f} s, under speech {tot_talk:.1f} s')
