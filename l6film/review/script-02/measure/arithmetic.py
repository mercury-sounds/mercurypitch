N={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def m(n):
    l=n[0]; acc=n[1:-1]; o=int(n[-1]); return 12*(o+1)+N[l]+acc.count('#')-acc.count('b')
def gaps(ns): 
    v=[m(x) for x in ns]; return [b-a for a,b in zip(v,v[1:])]
L={'c':'C4 C4 G4 G4 A4 A4 G4','fs':'F#4 F#4 C#5 C#5 D#5 D#5 C#5','e':'E4 E4 B4 B4 C#5 C#5 B4','a':'A3 A3 E4 E4 F#4 F#4 E4',
   'd3':'D3 D3 A3 A3 B3 B3 A3','d4':'D4 D4 A4 A4 B4 B4 A4','f3':'F3 F3 C4 C4 D4 D4 C4','f4':'F4 F4 C5 C5 D5 D5 C5','swap':'C4 C4 D4 D4 A4 A4 G4'}
out=[]
ref=gaps(L['c'].split())
for k,v in L.items():
    ns=v.split(); g=gaps(ns)
    shared=sorted(set(m(x)%12 for x in ns)&set(m(x)%12 for x in L['c'].split()))
    out.append(f"{k:5s} gaps {g} same as C line: {g==ref}; start offset {m(ns[0])-60:+d}; pitch classes shared with the C line {shared}; letters {'-'.join(x[:-1] for x in ns)}")
both='C4 C4 G4 G4 A4 A4 G4 F4 F4 E4 E4 D4 D4 C4'.split(); g=gaps(both)
out.append(f"both lines gaps {g}: leaps {sum(1 for x in g if abs(x)>2)}, steps {sum(1 for x in g if 0<abs(x)<=2)}, repeats {g.count(0)}, total {len(g)}")
sw=L['swap'].split(); c=L['c'].split()
out.append(f"swap keeps positions {[i+1 for i,(x,y) in enumerate(zip(sw,c)) if x==y]}; contour same {[ (x>0)-(x<0) for x in gaps(sw)]==[(x>0)-(x<0) for x in ref]}")
auld='C4 F4 F4 F4 A4 G4 F4 G4'.split(); out.append(f"auld gaps {gaps(auld)}; first leap {gaps(auld)[0]}; letters C D E F = 4")
out.append(f"E4 down 7 = MIDI {m('E4')-7} = A3 {m('A3')}; D3 to F3 = {m('F3')-m('D3')}; fifth minus fourth = {7-5} (a tone)")
pad=[m('C3'),m('G3'),m('C4')]; out.append(f"pad C3 G3 C4 intervals: {pad[1]-pad[0]} (fifth), {pad[2]-pad[1]} (fourth), {pad[2]-pad[0]} (octave)")
durs={'line':6*0.5+1.0,'two lines':12*0.5+2*1.0,'compare':4.0+0.6+4.0,'pair':0.6+0.15+0.8,'fourth-fifth':1.55*2+0.6,'octave':0.8+0.15+0.8,'sing':6*0.6+1.2,'count':0.8+0.2,'auld':0.5+0.75+0.25+0.5+0.5+0.75+0.25+0.5}
out.append('durations '+str(durs))
open('/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/review/script-02/measure/arithmetic.txt','w').write('\n'.join(out)+'\n')
print('\n'.join(out))
