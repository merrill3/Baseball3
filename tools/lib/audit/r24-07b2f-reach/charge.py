# 7b2f (543): who is charged with a ball that gets through, by direction: Savant's choice, and ours (whoever came nearest in seconds); of 100 hits past the infield, 80 mph up.   python3 -W ignore charge.py ARM
from lib43 import *
A=sav(); A=A[(A.hit==1)&(A.ev>=80)]; o=asked(toss(sys.argv[1])); o=o[o.thru&(o.ev>=80)]; print('steps from      ',s4(D[:-1]))
for R in 'RL':
    for t,d in (('Savant',A[(A.side==R)&(A.pd>110)]),('ours',o[o.R==(R=='R')])):
        k=B6(d.dp); N=np.bincount(k,minlength=16); 
        for p in (5,6,4,3): print(R,t,PN[p],s4(np.where(N>=80,100*np.bincount(k[d.pos.values==p],minlength=16)/np.maximum(N,1),np.nan)))
