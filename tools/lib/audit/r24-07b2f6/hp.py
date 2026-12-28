# 7b2f6f (583), 2: the check on Savant's positioning pages by hitter (every man on every plate appearance, hitters of 200 balls in play a side; 10 ft cells): nobody on, how the batter's mean start goes with his pull that season, and in the other season; the spread.   python3 -W ignore hp.py
import sys; sys.argv=['x','YEARS=2024,2025,2026']; from men import *
import glob,json; from multiprocessing import Pool
def one(f):
    y,b,s=os.path.basename(f)[:-5].split('-'); r=json.load(open(f)).get('positionData') or []; d=pd.DataFrame(r); 
    if not len(d): return None
    for c in ('pos_id','start_pos_x','start_pos_y'): d[c]=pd.to_numeric(d[c],errors='coerce')
    d=d[d.pos_id.between(3,6)&d.start_pos_y.notna()&(d.group_runners_on_cd=='0')&(d.bat_side==s)]; return pd.DataFrame(dict(y=int(y),batter=int(b),R=s=='R',pos=d.pos_id.astype(int),x=d.start_pos_x,yy=d.start_pos_y,who=d.name if 0 else d['name']))
if __name__=='__main__':
    with Pool(4) as P: h=pd.concat([x for x in P.map(one,sorted(glob.glob('/root/w/hp/*.json'))) if x is not None])
    r=np.random.default_rng(1); print('rows',len(h),'files',h.groupby(['y','batter','R']).ngroups,'cells x',sorted(h.x.dropna().unique())[:8]); h['a']=np.degrees(np.arctan2(h.x,h.yy)); h['d']=np.hypot(h.x,h.yy); q,g,w,mu,k=spray((2024,2025,2026)); h['key']=h.batter*100+(h.y-2000)*2+h.R
    v=lambda y,b,R:(lambda key:(key.map(g['sum'])-key.map(g['size'])*R.map(mu))/(key.map(g['size'])+k))(b*100+(y-2000)*2+R.astype(int))
    for ys,t in (((2024,2025),'2024-25'),((2026,),'2026')):
        for p in (5,6,4):
            for R in (True,False):
                x=h[h.y.isin(ys)&(h.pos==p)&(h.R==R)]; m=x.groupby(['y','batter']).agg(a=('a','mean'),d=('d','mean'),n=('a','size')).reset_index(); m['R']=R; m['pu']=v(m.y,m.batter,m.R)*(-1 if R else 1); oy=[v(m.y+e,m.batter,m.R) for e in (-1,1)]; m['po']=np.nanmean(np.array([o.values.astype(float) for o in oy]),0)*(-1 if R else 1); s=lambda c:(lambda u:np.polyfit(u[c],u.a,1,w=u.n**.5)[0])(m[m[c].notna()]); bt=lambda c:np.std([(lambda u:np.polyfit(u[c],u.a,1)[0])(m[m[c].notna()].sample(frac=1,replace=True,random_state=i)) for i in range(60)]); qd=m.pu.quantile([.25,.75]).values
                f=lambda z:' '.join('%.0f'%u for u in np.percentile(z,[10,25,50,75,90]))
                print('%s %s v %s, %d hitters: a degree of his pull %+.2f (%.2f), read from his other seasons %+.2f (%.2f); quarters %+.1f; angle: sd over all %.1f, of hitters\' means %.1f; depth sd %.1f; angle %s, depth %s'%(t,PN[p],'LR'[R],len(m),s('pu'),bt('pu'),s('po'),bt('po'),m.a[m.pu*(-1 if R else 1)>=(-qd[0] if R else qd[1])].mean()-m.a[m.pu*(-1 if R else 1)<=(-qd[1] if R else qd[0])].mean(),x.a.std(),max(m.a.var()-(x.groupby(['y','batter']).a.var()/m.set_index(['y','batter']).n).mean(),0)**.5,x.d.std(),f(x.a+0*r.random(len(x))),f(x.d)))
