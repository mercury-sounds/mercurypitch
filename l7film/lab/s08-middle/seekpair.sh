#!/bin/bash
# seekpair <scene> <target> <earlier,...>: the probe's PNG of target reached directly and after the earlier times
P=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film; cd $P; D=lab/$1/probe; mkdir -p $D
tt=$(printf '%.2f' $2)
../bin/heavy node lab/s08-middle/probe.mjs $1 $2 --shots --png >/dev/null 2>&1; mv $D/t$tt.png $D/direct.png
../bin/heavy node lab/s08-middle/probe.mjs $1 $3,$2 --shots --png >/dev/null 2>&1; mv $D/t$tt.png $D/seq.png
for x in ${3//,/ }; do rm -f $D/t$(printf '%.2f' $x).png; done
python3 -I -c "
from PIL import Image; import numpy as np
D='$P/$D/'
a=np.asarray(Image.open(D+'direct.png').convert('RGB')).astype(int); b=np.asarray(Image.open(D+'seq.png').convert('RGB')).astype(int)
d=np.abs(a-b).max(axis=2); ys,xs=np.nonzero(d>0)
print('$1 $2 after $3: differ',(d>0).sum(),'>16',(d>16).sum(),'max',d.max(), (xs.min(),xs.max(),ys.min(),ys.max()) if len(xs) else '')"
