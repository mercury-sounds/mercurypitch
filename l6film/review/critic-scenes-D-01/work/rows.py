import sys
from PIL import Image
f=sys.argv[1]; x0,x1=int(sys.argv[2]),int(sys.argv[3]); thr=int(sys.argv[4]) if len(sys.argv)>4 else 90
im=Image.open(f).convert('L'); W,H=im.size; px=im.load()
runs=[];cur=None
for y in range(H):
  on=any(px[x,y]>thr for x in range(x0,x1))
  if on and cur is None: cur=y
  if not on and cur is not None: runs.append((cur,y-1)); cur=None
prev=None
for a,b in runs:
  xs=[x for x in range(x0,x1) for y in range(a,b+1) if px[x,y]>thr]
  print('y %4d-%4d  h %3d  x %4d-%4d  gap_above %s'%(a,b,b-a+1,min(xs),max(xs), (a-prev-1) if prev is not None else '-'))
  prev=b
