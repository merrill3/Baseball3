# 7b2g2 part 2: how far a hard ball flies and what fence it meets, ours (dist.js, seeds 104 to 107, m9) against MLB's.   python3 -W ignore fly.py [2026]
from g2 import *; M=real(); m=M[(M.c==2)&M.ev.notna()&M.la.notna()].copy(); m['dist']=pd.to_numeric(m.hit_distance_sc,errors='coerce'); m['hr']=(m.events=='home_run')*1.; m['pull']=m.p; m['f']=np.where(m.R,-1,1)*m.p; m=m[(m.pull.abs()<=45)&m.dist.notna()&(m.la>=10)]
o=[]
for s in range(104,108): x=pd.DataFrame(np.fromfile('/root/w/ours/dist-%d.f32'%s,'f4').reshape(-1,16).astype('f8'),columns='ev la f pull dist hr fence wall park aa spinZ dragZ L t air x'.split()); pk=json.load(open('/root/w/ours/dist-%d.pk'%s)); x['pk']=[pk[int(i)] for i in x.park]; o.append(x[~x.pk.str.contains('Vieux-Port')])
D=pd.concat(o); D=D[D.pull.abs()<=45]; print(len(m),len(D),'homers of 100 of these',round(100*m.hr.mean(),1),round(100*D.hr.mean(),1)); be=[95,97.5,100,102.5,105,107.5,112]
print('distance, ours less MLB\'s: middle, 10th, 90th (ft); homers of 100, ours less MLB\'s')
for a,b in ((12,16),(16,20),(20,24),(24,28),(28,32),(32,36),(36,40),(40,45)):
    r=[]
    for u,v in zip(be,be[1:]): x,y=[q[q.la.between(a,b)&q.ev.between(u,v)] for q in (m,D)]; r.append('%+4.0f %+4.0f %+4.0f %+5.1f'%(*(y.dist.quantile([.5,.1,.9]).values-x.dist.quantile([.5,.1,.9]).values),100*(y.hr.mean()-x.hr.mean())) if min(len(x),len(y))>60 else '        .           ')
    print('  %d to %d | %s'%(a,b,' | '.join(r)))
print('  speeds',be); print('\nmiddle distance less MLB by direction (pull +), 98 to 106 mph'); eb=[-45,-30,-15,0,15,30,45]
for a,b in ((20,24),(24,28),(28,32),(32,36),(36,40)): print('  %d to %d %s'%(a,b,T([D[D.la.between(a,b)&D.ev.between(98,106)&D.pull.between(u,v)].dist.median()-m[m.la.between(a,b)&m.ev.between(98,106)&m.pull.between(u,v)].dist.median() for u,v in zip(eb,eb[1:])],'%+5.0f')))
dd=[315,330,345,360,375,390,405,420,440]; print('\nfences: homers of 100 by distance flown',dd,'direction in the field (- left)')
for u,v in zip(eb,eb[1:]): print('  %+d to %+d MLB %s | ours %s'%(u,v,*[T([100*q[q.f.between(u,v)&q.la.between(20,40)&q.dist.between(a,b)].hr.mean() for a,b in zip(dd,dd[1:])],'%4.0f') for q in (m,D)]))
# carried: homers of 100 of balls 95 up, 16 to 40, if only the flight, or only the fences, were MLB's: chance of a homer as MLB's or our curve of distance by direction, on MLB's or our distances given the same ball
from itertools import product
db=np.arange(250,481,10); cv=lambda q:q.assign(b=np.clip(np.digitize(q.dist,db),0,24),d=np.clip(((q.f+45)//15).astype(int),0,5)).groupby(['d','b']).hr.mean().unstack().interpolate(axis=1).ffill(axis=1).bfill(axis=1).values
w=lambda q:q[(q.ev>=95)&q.la.between(16,40)]; cm,co=cv(w(m)),cv(w(D)); say=lambda q,c:100*c[np.clip(((q.f+45)//15).astype(int),0,5),np.clip(np.digitize(q.dist,db),0,24)-0].mean() if c.shape[1]>24 else 100*c[np.clip(((q.f+45)//15).astype(int),0,5),np.clip(np.digitize(q.dist,db),0,c.shape[1]-1)].mean()
print('\nhomers of 100 balls 95 up at 16 to 40: MLB %.1f, ours %.1f'%(100*w(m).hr.mean(),100*w(D).hr.mean()))
c5=lambda q:q.assign(e=np.digitize(q.ev,[97.5,100,102.5,105,107.5]),l=((q.la-16)//4).clip(0,5).astype(int),d=((q.pull+45)//15).clip(0,5).astype(int)); a,b=c5(w(m)),c5(w(D)); pa=a.groupby(['e','l','d']).size()/len(a); pb=b.groupby(['e','l','d']).size()/len(b); b['w']=(pa/pb).reindex(pd.MultiIndex.from_frame(b[['e','l','d']])).fillna(0).values; h=lambda q,c,wt=None:100*np.average(c[np.clip(((q.f+45)//15).astype(int),0,5),np.clip(np.digitize(q.dist,db),0,c.shape[1]-1)],weights=wt)
print('  on MLB\'s mix of balls: our flight and fences %.1f; our flight, MLB\'s fences %.1f; MLB\'s flight, our fences %.1f; MLB\'s both %.1f'%(h(b,co,b.w),h(b,cm,b.w),h(a,co),h(a,cm)))
