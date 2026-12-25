# Weak grounders: which side, how often hits, late or jammed? MLB by year, and ours (state.md 506i).   python3 -I weakgb.py SEASONDIR ..
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
W='events stand launch_speed launch_angle hc_x hc_y spray inplay bunt plate_x plate_z release_speed bat_speed intercept_ball_minus_batter_pos_y_inches'.split(); H=['single','double','triple','home_run']
def load(p):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda c:c in W,low_memory=False) for f in sorted(glob.glob(p))],ignore_index=True)
    if 'spray' not in d: d['spray']=np.degrees(np.arctan2(pd.to_numeric(d.hc_x,errors='coerce')-125.42,198.27-pd.to_numeric(d.hc_y,errors='coerce')))
    for c in d.columns:
        if c not in('events','stand'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    s=np.where(d.stand=='R',1.,-1.); d['pull']=-d.spray*s; d['inn']=-d.plate_x*s; d['hit']=d.events.isin(H)*1.; d['sq']=d.launch_speed/(1.2277*d.bat_speed+.2277*.9*d.release_speed)
    return d[(d.inplay==1)&(d.bunt!=1)&(d.launch_angle<10)&d.spray.notna()]
with Pool(4) as p: A=p.map(load,['/root/b3-audit/ruled/pitches-%d-*'%y for y in(2024,2025,2026)]+[a+'/pitches-*' for a in sys.argv[1:]])
D={'2024':A[0],'2025':A[1],'2026':A[2],'MLB':pd.concat(A[:3]),'ours':pd.concat(A[3:])}
def sides(x): p,o=x[x.pull>15],x[x.pull<-15]; return 'pulled %.0f%%, other way %.0f%%, ratio %.1f; hits %.3f pulled, %.3f middle, %.3f other way'%(100*len(p)/len(x),100*len(o)/len(x),len(p)/len(o),p.hit.mean(),x[x.pull.abs()<=15].hit.mean(),o.hit.mean())
for n,x in D.items(): print(n,'| all grounders:',sides(x)); print('      under 75 mph:',sides(x[x.launch_speed<75]))
m=D['MLB'][D['MLB'].bat_speed>=50].dropna(subset=['intercept_ball_minus_batter_pos_y_inches','sq']).reset_index(drop=True); m['dep']=m.intercept_ball_minus_batter_pos_y_inches; q=pd.qcut(m.dep,5,labels=False)
print('MLB grounders by where the ball is met, deepest fifth to farthest out front: exit speed, share of the most, pull'); [print('  ',k,'%.0f in  %.1f mph  %.2f  %+.1f deg'%(x.dep.mean(),x.launch_speed.mean(),x.sq.median(),x.pull.mean())) for k,x in m.groupby(q)]
print('MLB, pull by how squarely it was hit (columns: share of the most under .5, .5-.7, .7-.85, .85+), inside, middle, away, each at the same depth (middle three fifths)')
for n,a,b in(('inside .4 ft+',.4,2),('middle',-.4,.4),('away .4 ft+',-2,-.4)):
    x=m[m.inn.between(a,b)]; print('  ',n,'  '.join('%+.1f (%d)'%(y.pull.mean(),len(y)) for lo,hi in((0,.5),(.5,.7),(.7,.85),(.85,1.3)) for y in[x[x.sq.between(lo,hi)]]),'| depth held: ','  '.join('%+.1f'%y.pull.mean() for lo,hi in((0,.5),(.5,.7),(.7,.85),(.85,1.3)) for y in[x[x.sq.between(lo,hi)&(q.reindex(x.index)==2)]]))
w=m[m.launch_speed<75]; print('of grounders under 75 mph, share met in each fifth, bat speed:',' '.join('%.0f%% (%.0f mph)'%(100*(q[w.index]==k).mean(),w[q[w.index]==k].bat_speed.mean()) for k in range(5)))
print('how soft (under 75 mph) by fifth: ',' '.join('%.0f%%'%(100*(m[q==k].launch_speed<75).mean()) for k in range(5)),'| and pull of the soft ones ',' '.join('%+.0f'%w[q[w.index]==k].pull.mean() for k in range(5)),'| of the rest ',' '.join('%+.0f'%m[(q==k)&(m.launch_speed>=75)].pull.mean() for k in range(5)))
