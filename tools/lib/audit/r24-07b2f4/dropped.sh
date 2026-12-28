#!/bin/sh
# 7b2f4 (560): MLB's balls in the air through our outfield: how many he had time for and dropped (BALL.miss), and caught, by launch.   sh dropped.sh ARM ..
H=$(cd "$(dirname "$0")" && pwd); for n in "$@"; do for k in "ih hh" "hf hf"; do for i in 0 1; do echo $n $k $i; done; done; done | H=$H DROP=1 xargs -P 3 -L1 sh -c 'node $H/field.js /root/w/copy61 $H/arms/$0.json /root/w/$2.f32 /root/w/t/dr-$1-$0.$3 $3 2 1'
python3 -W ignore - "$@" <<'P'
import sys,numpy as np,pandas as pd
B=[14,17,20,24,28,34,40,51]; print("MLB's balls through our outfield, of 100, by launch 14 17 20 24 28 34 40 to 50: he had time and dropped it (BALL.miss) | caught")
for a in sys.argv[1:]:
    V=[]
    for k,b in (('ih','hh'),('hf','hf')):
        q=pd.read_pickle('/root/w/%s.pkl'%b); o=np.concatenate([np.fromfile('/root/w/t/dr-%s-%s.%d'%(k,a,i),'f4').reshape(-1,32) for i in (0,1)]); o=o[o[:,1]>0]; j=o[:,0].astype(int); V.append(pd.DataFrame(dict(la=q.la.values[j],y=q.y.values[j],pc=o[:,27],dr=o[:,28])))
    v=pd.concat(V); v=v[v.y<2026]; g=v.groupby(pd.cut(v.la,B,right=False),observed=False); print('  %-4s dropped '%a+' '.join('%5.2f'%(100*x) for x in g.dr.mean())+' | caught '+' '.join('%5.1f'%(100*x) for x in g.pc.mean()))
P
rm -f /root/w/t/dr-*
