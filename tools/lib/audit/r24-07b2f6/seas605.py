# 7b2f6i (605), part 3: whole seasons on g8, today's legs against the point: low balls through, outs, infield hits, launch under 9.5 and under 10; all balls in play.   python3 -W ignore seas605.py
import numpy as np, pandas as pd
C='ev la L code had foul park air bases outs aa g'.split(); S=(545,546,547,548)
def one(a,s): d=pd.DataFrame(np.fromfile('/root/w/s5/%s-%s.f32'%(a,s),'f4').reshape(-1,12).astype('f8'),columns=C); d=d[(d.foul==0)&(d.park!=-1)]; d['hit']=d.code.between(8,11); d['thru']=d.had.between(6,8); d['out']=~d.hit&(d.code!=7); return d
def low(d,x): l=d[d.la<x]; return [1000*l.thru.mean(),100*l.out.mean(),1000*(l.hit&~l.thru).mean(),1000*l.hit.mean(),100*(l.code==7).mean(),100*(l.code==5).sum()/((l.bases%2==1)&(l.outs<2)).sum()]
N='through | outs of 100 | infield hits | hits | errors of 100 | double plays of 100 chances'; R={}
for x in (9.5,10):
    print('launch under',x,':',N)
    for a in ('g8','g8Q'): R[a]=np.array([low(one(a,s),x) for s in S]); print('  %-4s'%a,' | '.join('%.1f'%v for v in R[a].mean(0)))
    d=R['g8Q']-R['g8']; print('  the point less today\'s',' | '.join('%+.1f (%.1f)'%(v,e) for v,e in zip(d.mean(0),d.std(0,ddof=1)/2)))
B={a:np.array([[len(d),1000*d.hit.mean(),1000*(d.hit&(d.code<11)).sum()/(d.code<11).sum()] for d in (one(a,s) for s in S)]) for a in ('g8','g8Q')}
for a in B: print(a,'all balls in play a season %.0f, hits of 1,000 %.1f, on balls in play without home runs (errors in) %.1f'%tuple(B[a].mean(0)))
for x,y in (('by speed',[0,70,85,95,140]),):
    for a in ('g8','g8Q'):
        d=pd.concat([one(a,s) for s in S]); d=d[d.la<9.5]; k=pd.cut(d.ev,y,labels=False); print(a,x,'0 70 85 95: through',[round(1000*v) for v in d.thru.groupby(k).mean()],'outs',[round(100*v,1) for v in d.out.groupby(k).mean()],'share',[round(100*v,1) for v in k.value_counts(normalize=True).sort_index()])
