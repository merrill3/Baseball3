# Doubles in the air: is it the wall, or balls cut off too soon?   SCR=.. python3 wall.py BALLS TOSS.f32
import sys,os; sys.path.insert(0,'tools/lib/audit/r24-04jb3'); from front import *
r=pd.read_pickle(S+'/m/range.pkl'); print('wall chances',(r.wall==1).sum(),'of',len(r))
b=[pd.cut(r.t,np.arange(3,7.1,.25)),pd.cut(r.d,np.arange(0,141,8))]; free=r[r.wall==0].groupby(b,observed=False).out.agg(['mean','size']); w=r[r.wall==1]; k=w.groupby([pd.cut(w.t,np.arange(3,7.1,.25)),pd.cut(w.d,np.arange(0,141,8))],observed=False).out.agg(['mean','size']); f=free[free['size']>=25]['mean']; j=k.join(f.rename('free'),how='inner'); j=j[j['size']>0]
print('MLB: at the wall %.1f caught for 100; like chances away from it %.1f (%d)'%(100*(j['mean']*j['size']).sum()/j['size'].sum(),100*(j.free*j['size']).sum()/j['size'].sum(),j['size'].sum()))
for u,v in((0,.3),(.3,.6),(.6,.9),(.9,.99),(.99,1.01)): q=j[(j.free>=u)&(j.free<v)]; print('  easy as %.2f to %.2f: wall %.2f, free %.2f (%d)'%(u,v,(q['mean']*q['size']).sum()/q['size'].sum(),(q.free*q['size']).sum()/q['size'].sum(),q['size'].sum()))
B=sys.argv[1]; b=pd.read_pickle(B+'.pkl').reset_index(drop=True); h=np.fromfile(B+'.hang','<f4').reshape(-1,6); b['r'],b['h']=h[:,0],h[:,1]; t=toss(sys.argv[2]).drop_duplicates('i').set_index('i').reindex(range(len(b)))
b['k']=b.events.map({'single':1,'double':2,'triple':3,'home_run':4}).fillna(0); b['kt']=np.where(t.code>=8,t.code-7,0); b['pm']=2.375*np.hypot(b.hc_x-126,205-b.hc_y); b['po']=np.hypot(t.x,t.y); b['fence']=np.nan
print('deep balls, r 330 up, by feet: caught, doubles, triples, homers for 100: MLB | ours')
for u in range(310,430,15):
    q=b[(b.r>=u)&(b.r<u+15)]; c=~b.events.isin(['single','double','triple','home_run','field_error']); print('  %d %5d | %5.1f %5.1f %5.1f %5.1f | %5.1f %5.1f %5.1f %5.1f'%(u,len(q),100*c[q.index].mean(),*(100*(q.k==z).mean() for z in(2,3,4)),100*(q.kt==0).mean(),*(100*(q.kt==z).mean() for z in(2,3,4))))
print('hits in both that come down in front, 8 to 25 degrees: where picked up, feet from home, MLB | ours; doubles or more for 100 MLB | ours')
q=b[(b.k.between(1,3))&(b.kt.between(1,3))&b.launch_angle.between(8,25)]
for n,g in q.groupby(pd.cut(q.pull,[-45,-30,-15,0,15,30,45]),observed=True): print('  pull %-12s %5d | %.0f %.0f | %.1f %.1f | spread %.0f %.0f'%(n,len(g),g.pm.median(),g.po.median(),100*(g.k>1).mean(),100*(g.kt>1).mean(),g.pm.std(),g.po.std()))
g=q.assign(gap=pd.cut(q.pm,[0,200,225,250,275,300,325,350,420])); print(g.groupby('gap',observed=True).agg(n=('k','size'),mlb=('k',lambda v:100*(v>1).mean())).T.round(1).to_string()); g=q.assign(gap=pd.cut(q.po,[0,200,225,250,275,300,325,350,420])); print(g.groupby('gap',observed=True).agg(n=('k','size'),ours=('kt',lambda v:100*(v>1).mean())).T.round(1).to_string())
