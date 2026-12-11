import sys, math
sys.path.insert(0,'/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/review/storyboard-01/work')
from m import *
bands=[('Bass',222,438,370,658,348,330),('Baritone',474,690,334,622,312,582),('Tenor',726,942,274,562,252,834),('Alto',978,1194,214,502,192,1086),('Mezzo-soprano',1230,1446,166,454,144,1338),('Soprano',1482,1698,130,418,108,1590)]
boxes={}
for n,x0,x1,y0,y1,base,cx in bands:
    b=box(n,cx,base,36,'outfit','c'); boxes[n]=b
    print(n,b,'own bar top gap',round(y0-2-b[3],1))
def rr(a,b): return math.hypot(max(a[0]-b[2],b[0]-a[2],0),max(a[1]-b[3],b[1]-a[3],0))
for i in range(5):
    n=bands[i][0]; m=bands[i+1]
    # name i vs bar i+1 (outer edge 2px)
    bar=(m[1]-2,m[3]-2,m[2]+2,m[4]+2)
    print(n,'vs bar',m[0],round(rr(boxes[n],bar),1),'| name',m[0],'vs name',n,round(rr(boxes[n],boxes[m[0]]),1))
    barp=(bands[i][1]-2,bands[i][3]-2,bands[i][2]+2,bands[i][4]+2)
    print(m[0],'name vs bar',n,round(rr(boxes[m[0]],barp),1))
# tags tenor? alto?
print('tenor?',box('tenor?',834,252,36,'outfit','c'),'alto?',box('alto?',1086,192,36,'outfit','c'))
# chip
print('chip text', box('voice type: a name for a kind of voice',250,742,32))
print('summary', box('1 range · 2 comfortable middles · 2 labels',960,772,40,'outfit','c'))
print('label not a box', box('a label, not a box',250,744,56,'serif'))
print('spans overlap', box('the spans overlap',660,742,32))
print('broad', box('broad bands; books draw them differently',1000,742,30,'inter'))
print('Singer A', box('Singer A',1114,128,36,'outfit','r'), 'Singer B', box('Singer B',1146,128,36))
print('could be sop', box('could be a soprano',860,690,36,'outfit','c'), box('could be a mezzo-soprano',1400,690,36,'outfit','c'))
print('where', box('where it is most comfortable',1290,340,36), box('how it sounds',1290,400,36))
