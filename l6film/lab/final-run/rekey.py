"""Map a scene time on the scratch clock to the same moment on the final clock, by the cues' edges.

  python3 -I lab/final-run/rekey.py <scene-id> t,t,...     prints the new scene times, comma separated
  python3 -I lab/final-run/rekey.py --film T,T,...          old film times to new film times

Old: backup-pre-voices/cues.json and backup-pre-voices/assets/scenes.js. New: cues.json, assets/scenes.js.
Piecewise linear between every cue's start and end on both clocks (a lab helper of the final run)."""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def load(cues, scenes):
    c = json.load(open(os.path.join(R, cues)))['cues']
    sj = open(os.path.join(R, scenes)).read()
    return c, json.loads(sj[sj.index('=') + 1:].strip().rstrip(';'))
oc, osc = load('backup-pre-voices/cues.json', 'backup-pre-voices/assets/scenes.js')
nc, nsc = load('cues.json', 'assets/scenes.js')
pts = sorted({(oc[k][e], nc[k][e]) for k in oc if k in nc for e in ('start', 'end')})
pts = [(0.0, 0.0)] + pts
def mp(T):
    for (a, A), (b, B) in zip(pts, pts[1:]):
        if a <= T <= b:
            return A if b == a else A + (B - A) * (T - a) / (b - a)
    return pts[-1][1] + (T - pts[-1][0])
sid, ts = sys.argv[1], [float(x) for x in sys.argv[2].split(',')]
if sid == '--film':
    print(','.join(f'{mp(T):.2f}' for T in ts)); sys.exit()
D = nsc[sid]['end'] - nsc[sid]['start']
print(','.join(f"{min(D - 0.01, max(0.0, mp(osc[sid]['start'] + t) - nsc[sid]['start'])):.2f}" for t in ts))
