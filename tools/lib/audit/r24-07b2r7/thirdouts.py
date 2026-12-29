# 7b2r7b's first small thing: outs on tag-ups, 632's count beside 635's.   python3 -W ignore thirdouts.py > out/thirdouts.txt
#   as in 635 (both.py): out = he ended out, wherever; as in 632 (prep61.py): out = put out at the base he tagged up for or past it. Doubled off: put out at the base he stood on.
import sys; sys.path[:0]=['../r24-07b2r']; import both,numpy as np,pandas as pd
M=both.mlb(); T=[('632 hbf 591-8',both.ours('hbf',[591,592,593,594,595,596,597,598],'/root/w/r632')),('603-6',both.ours('hbf',[603,604,605,606],'/root/w/r632')),('619-22',both.ours('hbf',[619,620,621,622],'/root/w/r619'))]; H4=both.ours('hbf',[623,624,625,626],'/root/w/r635'); HM=both.ours('hbm',[623,624,625,626],'/root/w/r635'); H16=pd.concat([d for _,d in T],ignore_index=True)
er=lambda k,n:100*np.sqrt(max(k,1)/n*(1-k/n)/n) if n else 0
def two(d,mlb):
    n=len(d); a=d.out.sum(); off=(d.out*(d.ob<d.to)).sum() if mlb else 0; t=d.tried.sum(); return n,t,a,off
def show(d,mlb):
    n,t,a,off=two(d,mlb); t2,a2=t-off,a-off; return ('635: goes %.1f, outs %.1f [%d of %d] | '%(100*t/n,100*a/t,a,t) if mlb else '')+'doubled off %d | '%off*mlb+'632: goes %.1f (%.1f), outs %.1f (%.1f) [%d of %d]'%(100*t2/n,er(t2,n),100*a2/t2,er(a2,t2),a2,t2)
for k,l in (('f2t','SECOND TO THIRD (no man on third)'),('f3h','THIRD TO HOME')):
    print(l)
    for o,c in (('all',lambda d:d.outs<2),('none out',lambda d:d.outs==0),('one out',lambda d:d.outs==1)):
        print(' '+o)
        for n,d,m in [('MLB %d'%y,M[M.y==y],1) for y in (2024,2025,2026)]+[('MLB all',M,1),('hbf, 16 seasons',H16,0),('hbf 623-6',H4,0),('hbm 623-6',HM,0)]: print('   %-16s '%n+show(d[(d.kind==k)&c(d)],m))
print('ON HITS: outs at a base before the one counted, in the B gates (MLB): '+', '.join('%s %d of %d outs'%(k,((M.kind==k)&(M.out==1)&(M.ob<M.to)).sum(),((M.kind==k)&(M.out==1)).sum()) for k in ('s13','s2h','d1h')))
o=M[(M.kind=='f2t')&(M.out==1)&(M.ob>=3)]; print('MLB, outs at third or past it, by field: '+str(o.pos.value_counts().to_dict())+'; the ball a liner or lower (under 20 degrees) %d of %d; ours (16 seasons) by field %s'%((o.la<20).sum(),len(o),H16[(H16.kind=='f2t')&(H16.out==1)].pos.value_counts().to_dict()))
