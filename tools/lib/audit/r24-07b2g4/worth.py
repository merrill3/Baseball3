# 7b2g4 part 4b: what the shape is worth on OUR fielders (g8's legs): low balls through if direction were MLB's (then speed and launch too), by weighting our seasons' balls; and the control, ours weighted to itself split in halves.   python3 -W ignore worth.py
import sys; sys.path.insert(0,'../r24-07b2f6'); src=open('../r24-07b2f6/seas605.py').read().split('\nN=')[0].replace('545,546,547,548','104,105,106,107'); exec(src)
from dd import *; J=json.load(open('../r24-07b2r5i/arms/g8.json'))['SWING.steer']['turn']; M=mlb(); M=M[(M.la<=9)]
def ourf(a):
    d=pd.concat([one(a,s).assign(seed=s) for s in S]); d=d[d.la<9.5].copy(); C=pd.DataFrame(np.concatenate([np.fromfile('/root/w/s5/%s-%s.f32'%(a,s),'f4').reshape(-1,12) for s in S]).astype('f8')); C=C[(C[5]==0)&(C[6]!=-1)&(C[1]<9.5)]; sp=C[11].values; pull=np.where(C[2]==1,sp,-sp); T1=np.interp(C[1],J['la'],J['by']); u=(pull-J['at'])/J['W']; d['land']=pull+T1*u/np.sqrt(1+u*u); d['R']=d.L==0; d['la']=np.round(d.la); return d
DB=np.arange(-42.5,43,2.5); EB=[70,85,95]; LB=[-20,-5,3]
def key(d,l): 
    k=d.R.values*1
    for c,b in l: k=k*50+np.digitize(d[c],b)
    return k
def weigh(o,t,l): a,b=key(o,l),key(t,l); n=max(a.max(),b.max())+1; x,y=np.bincount(a,minlength=n)/len(a),np.bincount(b,minlength=n)/len(b); w=(y/np.maximum(x,1e-12))[a]; return 1000*(o.thru.values*w).sum()/w.sum()
for a in ('g8','cA'):
    o=ourf(a); print('\n',a,'through %.1f of 1,000 (under 9.5)'%(1000*o.thru.mean()),'| middle and lines, direction 10 50 90, R',T(o.land[o.R].quantile([.1,.5,.9]),'%.1f'),'L',T(o.land[~o.R].quantile([.1,.5,.9]),'%.1f')); h=o[o.seed<106],o[o.seed>=106]; print('   control: first half weighted to the second\'s direction by speed %.1f, plain %.1f and %.1f'%(weigh(h[0],h[1],[('land',DB),('ev',EB)]),1000*h[0].thru.mean(),1000*h[1].thru.mean()))
    for yr in ((2024,2025),(2026,)):
        t=M[M.yr.isin(yr)]; print('   to MLB\'s',yr,'direction %.1f | direction by speed %.1f | speed alone %.1f | launch alone %.1f | direction, speed, launch %.1f'%tuple(weigh(o,t,l) for l in ([('land',DB)],[('land',DB),('ev',EB)],[('ev',EB)],[('la',LB)],[('land',DB[::2]),('ev',EB),('la',LB)])))
print('\nhitters (low balls 85 up, seasons of 60 up, luck taken off): each one\'s mean direction, 10 25 50 75 90 and sd'); m=mlb(); m=m[(m.yr<2026)]
def hs(b,l):
    g=pd.DataFrame(dict(b=b,l=l)).groupby('b').l.agg(['mean','var','size']); g=g[g['size']>=60]; e=(g['var']/g['size']).mean(); v=g['mean'].var(); r=np.sqrt(max(0,v-e)/v); q=g['mean'].median()+(g['mean']-g['mean'].median())*r; return T(q.quantile(Q5),'%.1f')+' sd %.2f (%d)'%(np.sqrt(max(0,v-e)),len(g))
import inspect
bc='batter' if 'batter' in m else None; mm=real((2024,2025))[['game_pk','at_bat_number','batter','c']]; mm=mm[mm.c==2]; m2=sel(m,'low','85 up'); m2=m2 if bc else m2.merge(mm,on=['game_pk','at_bat_number'])
for R in (True,False):
    q=m2[m2.R==R]; print('  ','R' if R else 'L','MLB',hs(q.batter.astype(str)+'-'+q.yr.astype(str),q.land),end='')
    for a in ('g8a','cA'):
        o=[]; x=pd.concat([played(a,[s]).assign(sd_=s) for s in (104,105,106,107)]); x=x[(x.c==2)&(x.la<9.5)&(x.ev>=85)&(x.R==R)&~x.parkname.str.contains('Mile|Denver|Colorado')]; print(' |',a,hs(x.batter.astype(str)+'-'+x.sd_.astype(str),x.land),end='')
    print()
