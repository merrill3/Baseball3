# Do MLB's outfielders stand deeper for hitters who hit it far? Each chance of range.pkl is matched to its batted ball (same game, fielder and spot); where a ball goes straight over or in front of a fielder, his depth on that pitch is its distance less or plus the feet he had to go.   SCR=.. python3 depth25.py
import sys; sys.path.insert(0,'tools/lib/audit/r24-04b25'); from spare import *
b=balls('balls'); r=mlb(); r['game_pk']=pd.to_numeric(r.pk); r['n']=range(len(r))
b['bx'],b['by']=2.5*(b.hc_x-125.42),2.5*(198.27-b.hc_y); b['n2']=range(len(b))
o=pd.concat([b.assign(id=pd.to_numeric(b['fielder_%d'%p],errors='coerce'),pos=p) for p in(7,8,9)]); m=r[['game_pk','id','pos','lx','ly','sx','sy','d','t','n','back','out','wall','z']].merge(o[['game_pk','id','pos','bx','by','batter','stand','ev','la','n2','hit_distance_sc','home_team']],on=['game_pk','id','pos'])
m['e']=np.hypot(m.lx-m.bx,m.ly-m.by); m=m.sort_values('e').drop_duplicates('n').drop_duplicates('n2'); print('chances',len(r),'matched',len(m),'within 25 ft',(m.e<25).sum()); m=m[(m.e<25)&(m.la>8)].copy()
f=b[(b.la.between(20,40))].copy(); f['far']=pd.to_numeric(f.hit_distance_sc,errors='coerce').astype(float); H=b.groupby('batter').ev.agg(n='size',q=lambda x:x.nlargest(max(1,len(x)//2)).mean()); H=H[H.n>=100]; m=m.join(H.q,on='batter'); m=m[m.q.notna()]; m['h']=m.q-H.q.mean()
A=lambda x,y:np.degrees(np.arctan2(x,y)); m['ang']=A(m.lx,m.ly)-A(m.sx,m.sy); m['r']=pd.to_numeric(m.hit_distance_sc,errors='coerce').astype(float); m['dep']=np.hypot(m.sx,m.sy); q=m[(m.ang.abs()<4)&(m.wall==0)&(m.d>25)&m.r.notna()].copy(); q['got']=np.where(q.r>q.dep,q.r-q.d,q.r+q.d); q['x']=q.got-q.dep; q=q[q.x.abs()<60]
print('hitters',len(H),'best-half exit speed sd %.2f'%H.q.std(),'| balls straight at them',len(q),'extra depth sd %.1f'%q.x.std())
for n,s in(('back',q.r>q.dep),('in',q.r<=q.dep),('all',q.r>0)):
    for p in(7,8,9): w=q[s&(q.pos==p)]; c=np.polyfit(w.h,w.x,1); print(n,p,len(w),'feet deeper for 1 mph of the hitter: %.2f (se %.2f)'%(c[0],w.x.std()/w.h.std()/len(w)**.5),'at average %.1f'%c[1],'r %.2f'%np.corrcoef(w.h,w.x)[0,1],w.groupby(pd.cut(w.h,[-9,-4,-2,0,2,4,9])).x.mean().round(1).tolist())
