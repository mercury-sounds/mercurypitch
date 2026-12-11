import sys, math
sys.path.insert(0,'/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/review/storyboard-01/work')
from m import *
def seg_dist(p, a, b):
    (px,py),(ax,ay),(bx,by)=p,a,b
    dx,dy=bx-ax,by-ay
    t=max(0,min(1,((px-ax)*dx+(py-ay)*dy)/(dx*dx+dy*dy)))
    return math.hypot(px-(ax+t*dx),py-(ay+t*dy))
def box_seg(b, a, c, n=400):
    best=1e9
    for i in range(n+1):
        t=i/n; x=a[0]+t*(c[0]-a[0]); y=a[1]+t*(c[1]-a[1])
        best=min(best, math.hypot(max(b[0]-x,0,x-b[2]),max(b[1]-y,0,y-b[3])))
    return best
# (1) the viewer's label at F-sing
b=box('notice where it feels easiest',1200,474,54,'outfit','c')
print('notice @F-sing', b)
hill=[(600,528),(1160,285),(1240,285),(1800,528)]
for i in range(3):
    d=box_seg(b,hill[i],hill[i+1])
    print('  seg',i,'centre-line dist',round(d,1),'| dashed line edge',round(d-1.5,1),'| head r15 edge',round(d-15,1),'| head at breathe swell 1.15',round(d-17.25,1))
# same label at F-turn (world 36px centred 1300 base 420 -> F-turn 43.2px centred 1320, base 422.4)
b=box('notice where it feels easiest',1320,1.2*420-81.6,43.2,'outfit','c'); print('notice @F-turn',b)
hill=[(840,465.6),(1288,271.2),(1352,271.2),(1800,465.6)]
for i in range(3):
    d=box_seg(b,hill[i],hill[i+1]); print('  seg',i,round(d,1),'head r12 edge',round(d-12,1))
# world at F0
b=box('notice where it feels easiest',1300,420,36,'outfit','c'); print('notice @F0',b)
hill=[(900,456),(1273.3,294),(1326.7,294),(1700,456)]
for i in range(3):
    d=box_seg(b,hill[i],hill[i+1]); print('  seg',i,round(d,1),'head r10 edge',round(d-10,1))
