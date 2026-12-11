import math
def X(i): return 420+160*i
def Y(k): return 745-30*k
def place(s,dx,dy):
    return lambda x,y:(s*x+dx, s*y+dy)
def fr(s,ox,oy):
    return lambda x,y:(s*x+ox, s*y+oy)
LINES={'C':[0,0,7,7,9,9,7],'Fs':[6,6,13,13,15,15,13],'E':[4,4,11,11,13,13,11],'A':[-3,-3,4,4,6,6,4],'sw':[0,0,2,2,9,9,7],'l2':[5,5,4,4,2,2,0]}
def beads(pl,line):
    return [pl(X(i),Y(k)) for i,k in enumerate(LINES[line])]
def seg_dist(p,a,b):
    (px,py),(ax,ay),(bx,by)=p,a,b
    dx,dy=bx-ax,by-ay
    t=max(0,min(1,((px-ax)*dx+(py-ay)*dy)/(dx*dx+dy*dy)))
    cx,cy=ax+t*dx,ay+t*dy
    return math.hypot(px-cx,py-cy)
def rect_seg(rect,a,b,n=200):
    # min distance between rect (x0,y0,x1,y1) boundary/inside and segment, sampled
    x0,y0,x1,y1=rect
    best=1e9
    for i in range(n+1):
        t=i/n; x=a[0]+t*(b[0]-a[0]); y=a[1]+t*(b[1]-a[1])
        dx=max(x0-x,0,x-x1); dy=max(y0-y,0,y-y1)
        best=min(best,math.hypot(dx,dy))
    return best
def rect_circ(rect,c,r):
    x0,y0,x1,y1=rect
    dx=max(x0-c[0],0,c[0]-x1); dy=max(y0-c[1],0,c[1]-y1)
    return math.hypot(dx,dy)-r
def tbox(x,base,size,chars,fam='outfit',cap=0.7,desc=0.0,align='l'):
    w={'outfit':0.5,'inter':0.5,'mono':0.78,'serif':0.4}[fam]*size*chars
    if align=='r': x=x-w
    if align=='c': x=x-w/2
    return (x,base-cap*size,x+w,base+desc*size)

print('== Framings')
Fl=fr(1.2,-184,-104); print('F-lift rows',Fl(340,280),Fl(1500,760))
print(' F-lift line C',[tuple(round(v) for v in Fl(*b)) for b in beads(place(1,0,0),'C')])
Ft=fr(1.4,-472,-130); print('F-turn guide',Ft(1000,200),Ft(1640,512),'baselines',[round(Ft(0,b)[1],1) for b in (540,572,604,640,676)])
F2=fr(1.06,-42.8,-28.6); print('F-two about',(714*(1-1.06),476*(1-1.06)))
print('F-start: world x range', (0+32)/1.6,(1920+32)/1.6,' y', 376/1.6,(1080+376)/1.6)
print('F-bead', fr(2.4,-48,-816)(420,565))

print('\n== Places')
P0=place(1,0,-135); P1=place(1.2,-144,-186); B1=place(0.8,-22,-218); B2=place(0.8,-22,122); P4=place(1.1,-52,-158); P5=place(1,40,-320); RC=place(0.8,468,-74)
for n,p,rows in (('P0',P0,(0,15)),('P1',P1,(0,15)),('B1',B1,(0,9)),('B2',B2,(0,9)),('P4',P4,(0,15)),('P5',P5,(0,9)),('RC',RC,(0,15))):
    x0,yt=p(340,Y(rows[1])-15); x1,yb=p(1500,Y(rows[0])+15)
    print(n,'rows x',round(x0),round(x1),'y',round(yt),round(yb),'size',round(x1-x0),'x',round(yb-yt))
print('P1 C',[tuple(round(v,1) for v in b) for b in beads(P1,'C')])
print('B1 C',[tuple(round(v,1) for v in b) for b in beads(B1,'C')])
print('B2 l2',[tuple(round(v,1) for v in b) for b in beads(B2,'l2')])
print('P4 C',[tuple(round(v,1) for v in b) for b in beads(P4,'C')])
print('P4 sw',[tuple(round(v,1) for v in b) for b in beads(P4,'sw')])
print('RC C',[tuple(round(v,1) for v in b) for b in beads(RC,'C')])
M1=place(0.396,1045,39); M2=place(0.396,1045,180)
print('mini1',M1(340,280),M1(1500,760),' ghost C beads',[tuple(round(v,1) for v in b) for b in beads(M1,'C')][:2])
print('mini2',M2(340,Y(9)-15),M2(1500,Y(0)+15))

print('\n== S8 predict question vs dashed line (bead4sw -> bead5)')
sw=beads(P4,'sw'); c=beads(P4,'C')
q=tbox(1060,470,32,22)   # Is it still "Twinkle"?
print(' question box',[round(v,1) for v in q],' dist to dashed seg 4-5:',round(rect_seg(q,sw[3],sw[4]),1),' to ring7 r30:',round(rect_circ(q,c[6],30),1),' bead7 r22:',round(rect_circ(q,c[6],22),1))
pill1=(1040,494,1536,546); print(' pill1 to dashed seg',round(rect_seg(pill1,sw[3],sw[4]),1),' pill1 to ring7',round(rect_circ(pill1,c[6],30),1))

print('\n== S8 8i: second replay at P4 vs miniature 1 (x1180-1640,y150-340)')
m1=(1180,150,1640,340)
for i,b in enumerate(c):
    d=rect_circ(m1,b,30); print('  bead',i+1,tuple(round(v,1) for v in b),'ring r30 to mini1:',round(d,1),' bead r22:',round(rect_circ(m1,b,22),1))
row1a=tbox(300,210,36,38); row1b=tbox(300,258,48,15,'serif')
print('  row1 text boxes',[round(v) for v in row1a],[round(v) for v in row1b])
# shrink path P4 -> mini1 power2.inOut 270.94-271.54; left edge of chart rows at 271.35
def p2io(u): return 2*u*u if u<0.5 else 1-2*(1-u)**2
for t in (271.24,271.30,271.35,271.40,271.45):
    u=(t-270.94)/0.6; p=p2io(u); s=1.1+(0.396-1.1)*p; dx=-52+(1045+52)*p; dy=-158+(39+158)*p
    print('  t',t,'p',round(p,3),'chart left x',round(s*340+dx),'top y',round(s*280+dy),'bottom',round(s*760+dy),' bead1 Fs',tuple(round(v) for v in (s*420+dx,s*Y(6)+dy)))

print('\n== S7 after switch, line on A')
A=beads(P0,'A'); print(' beads on A',A[:2],'bottom',A[0][1]+20,' small letters cap top',739-0.7*24, ' letters before switch cap top',757-0.7*30)
print('\n== S6 syllables under band1 beads 1,2: bead bottom',beads(B1,'C')[0][1]+16,' cap top',422-0.7*26)
print('== S9 A3 label: bead left edge',1180-20,' label right 1150 -> gap',1180-20-1150)
print('== recap card1 numbers vs segments')
rc=beads(RC,'C'); rf=[(x,y-144) for x,y in rc]
nums=[(868,460,'0'),(996,376,'+7'),(1124,292,'0'),(1252,268,'+2'),(1380,244,'0'),(1508,268,'-2')]
for g,(x,b,txt) in enumerate(nums):
    box=tbox(x,b,30,len(txt),align='c'); 
    print('  gap',g+1,txt,'to lower seg',round(rect_seg(box,rc[g],rc[g+1]),1),'to upper seg',round(rect_seg(box,rf[g],rf[g+1]),1))
