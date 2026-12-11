import math
def X(i): return 420+160*i
def Y(k): return 745-30*k
def pl(s,dx,dy): return lambda x,y:(s*x+dx,s*y+dy)
B1=pl(0.8,-22,-218); B2=pl(0.8,-22,122)
L1=[0,0,7,7,9,9,7]; L2=[5,5,4,4,2,2,0]
b1=[B1(X(i),Y(k)) for i,k in enumerate(L1)]; b2=[B2(X(i),Y(k)) for i,k in enumerate(L2)]
syl1=["Twin-","kle,","twin-","kle,","lit-","tle","star"]; syl2=["How","I","won-","der","what","you","are"]
def tb(cx,base,size,n,cap=0.7): w=0.5*size*n; return (cx-w/2,base-cap*size,cx+w/2,base)
sboxes=[('syl1 '+s,tb(b[0],422,26,len(s))) for s,b in zip(syl1,b1)]+[('syl2 '+s,tb(b[0],762,26,len(s))) for s,b in zip(syl2,b2)]
def rr(a,b):
    dx=max(a[0]-b[2],b[0]-a[2],0); dy=max(a[1]-b[3],b[1]-a[3],0); return math.hypot(dx,dy)
def rc(a,c,r):
    dx=max(a[0]-c[0],0,c[0]-a[2]); dy=max(a[1]-c[1],0,c[1]-a[3]); return math.hypot(dx,dy)-r
def flight(name,x0,base0,x1c,base1,txt,beads_all):
    worst={}
    for i in range(0,201):
        p=i/200; size=64+(30-64)*p; w=0.5*size*len(txt)
        # start left-aligned at x0; end centred at x1c
        xl=x0+(x1c-0.5*30*len(txt)-x0)*p; base=base0+(base1-base0)*p
        box=(xl,base-0.7*size,xl+w,base)
        for n,sb in sboxes:
            d=rr(box,sb)
            if d<12 and (n not in worst or d<worst[n][0]): worst[n]=(round(d,1),round(p,2))
        for j,(bn,c) in enumerate(beads_all):
            d=rc(box,c,16)
            if d<12 and (bn not in worst or d<worst[bn][0]): worst[bn]=(round(d,1),round(p,2))
    print(name,'->',worst if worst else 'clear')
beads_all=[('band1 bead%d'%(i+1),b) for i,b in enumerate(b1)]+[('band2 bead%d'%(i+1),b) for i,b in enumerate(b2)]
flight('+7 to gap2 strip1',1552,442,506,462,'+7',beads_all)
flight('-2 to gap6 strip1',1552,262,1018,462,'-2',beads_all)
flight('-1 to gap2 strip2',1552,402,506,802,'-1',beads_all)
# P5.7 glide in S9: from x500 base190 (34px, 6 chars) to x800 base644 (36px)
tiles=[('tile '+n,(550,y-13,580,y+13)) for n,y in (('C',425),('D',365),('E',305),('F',275),('G',215))]
counts=[('count',(527,y-9,540,y+9)) for y in (425,365,305,275,215)]
def segd(box,a,b,n=100):
    best=1e9
    for i in range(n+1):
        t=i/n; x=a[0]+t*(b[0]-a[0]); y=a[1]+t*(b[1]-a[1])
        dx=max(box[0]-x,0,x-box[2]); dy=max(box[1]-y,0,y-box[3]); best=min(best,math.hypot(dx,dy))
    return best
worst={}
for i in range(201):
    p=i/200; x=500+300*p; base=190+454*p; box=(x,base-24,x+102,base)
    for n,t in tiles+counts:
        d=rr(box,t)
        if d<12: worst[n]=min(worst.get(n,99),round(d,1))
    for n,(a,b) in (('measure x620',((620,405),(620,215))),('leap seg',((620,425),(780,215))),('hairline',((620,215),(760,215)))):
        d=segd(box,a,b)
        if d<12: worst[n]=min(worst.get(n,99),round(d,1))
    for n,c in (('bead2',(620,425)),('bead3',(780,215)),('bead1',(460,425))):
        d=rc(box,c,20)
        if d<12: worst[n]=min(worst.get(n,99),round(d,1))
    for n,t in (('label 5 letters',(880,302,1240,330)),('label 7 semitones',(880,362,1280,400))):
        d=rr(box,t)
        if d<12: worst[n]=min(worst.get(n,99),round(d,1))
print('P5.7 straight glide ->',worst)
