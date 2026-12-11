# Check the assembled scratch voice track against the cue sheet: length, and that every sound slot
# and pause is free of speech (no line over a tune, an interval or the viewer's turn).
import json, wave, struct, math, array
P6='/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film'
c=json.load(open(P6+'/cues.json')); cues=c['cues']
w=wave.open(P6+'/assets/audio/voice.wav'); sr=w.getframerate(); ch=w.getnchannels(); sw=w.getsampwidth(); n=w.getnframes()
print('voice.wav', sr, 'Hz', ch, 'ch', sw*8, 'bit', n/sr, 's; cue total', c['total'])
raw=w.readframes(n); w.close()
a=array.array('h'); a.frombytes(raw)
if ch==2: a=a[::2]
def rms(t0,t1):
    i0=max(0,int(t0*sr)); i1=min(len(a),int(t1*sr))
    if i1<=i0: return 0
    s=0
    seg=a[i0:i1]
    for x in seg[::4]: s+=x*x
    return math.sqrt(s/(len(seg[::4]) or 1))
def db(x): return -120 if x<=0 else 20*math.log10(x/32768)
out=[]
worst=None
for k,cu in cues.items():
    if cu['type'] in ('sound','pause','sting'):
        r=db(rms(cu['start'],cu['end']))
        out.append((r,k,cu['start'],cu['end']))
out.sort(reverse=True)
print('loudest non-speech slots in the voice track (dBFS rms):')
for r,k,a0,z0 in out[:6]: print(f'  {k:12s} {a0:7.2f}-{z0:7.2f} {r:7.1f} dB')
ls=[(db(rms(cu['start'],cu['end'])),k) for k,cu in cues.items() if cu['type']=='line']
ls.sort()
print('quietest lines:', [(k,round(r,1)) for r,k in ls[:4]], 'loudest:', [(k,round(r,1)) for r,k in ls[-4:]])
blue=[r for r,k in ls if k.startswith('b')]; orange=[r for r,k in ls if k.startswith('o')]
print('mean line level Merc %.1f dB (n=%d), Tavi %.1f dB (n=%d)'%(sum(blue)/len(blue),len(blue),sum(orange)/len(orange),len(orange)))
# peak
pk=max(abs(x) for x in a[::3]); print('peak dBFS', round(db(pk),1))
