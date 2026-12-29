# 7b2s part 1: how often the man on first goes with the pitch.   python3 -I -W ignore going.py > out/going.txt      (after pitches.py, ../r24-07b2z/chances.py for the runners' numbers, sprint pages)
import pandas as pd,numpy as np
p=pd.read_pickle('/root/w/s/p.pkl'); M=pd.read_pickle('/root/w/ids.pkl'); rng=np.random.default_rng(1)
V=pd.concat([pd.read_csv('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig').assign(y=y) for y in (2024,2025,2026)])[['player_id','y','sprint_speed']].drop_duplicates(['player_id','y']); p['who']=p.w1.map(M); p=p.merge(V.rename(columns={'player_id':'who','sprint_speed':'v'}),on=['who','y'],how='left')
W=pd.read_pickle('/root/w/who.pkl'); e=W.ev.str; bunt=(e.contains(r'/B[GPLF]?(?:\d|/|\.|$|-|S|\+)')|e.contains('/SH')).values; p['bunt']=((p.res=='play')&bunt[p.row.values])|p.ch.isin(list('LO'))
B=p[(p.res=='play')&~p.bunt]; print('pitches',len(p),'balls in play, bunts out',len(B),'speed known of 100: %.1f'%(100*p.v.notna().mean()))
def er(d):   # games drawn again
    g=d.groupby('gid').go.agg(['sum','size']).values; n=len(g); i=rng.integers(0,n,(200,n)); s=g[i].sum(1); return (100*s[:,0]/s[:,1]).std()
def row(n,f):
    a,b=p[f(p)],B[f(B)]; print('  %-26s | %5.2f (%.2f) [%d] | %5.2f (%.2f) [%d] | %s | %s | %4.1f'%(n,100*a.go.mean(),er(a),len(a),100*b.go.mean(),er(b),len(b),' '.join('%.1f'%(100*g.go.mean()) for _,g in a.groupby('y')),' '.join('%.1f'%(100*g.go.mean()) for _,g in b.groupby('y')),100*len(b)/len(B)))
print('GOING OF 100: pitches (error) [n] | balls in play (error) [n] | pitches by year | in play by year | share of the balls in play')
al=lambda d:d.y>0; row('all',al)
for o,n in ((1,'first alone'),(3,'first and second'),(5,'first and third'),(7,'full')): row(n,lambda d,o=o:d.occ==o)
for o in (0,1): row('%d out'%o,lambda d,o=o:d.outs==o)
row('full count',lambda d:d.full); row('not a full count',lambda d:~d.full)
for o in (0,1):
    for oc,n in ((1,'first alone'),(3,'first and second'),(5,'first and third'),(7,'full')): row('full count, %d out, %s'%(o,n),lambda d,o=o,oc=oc:d.full&(d.outs==o)&(d.occ==oc))
for b in range(4):
    for k in range(3): row('count %d-%d'%(b,k),lambda d,b=b,k=k:(d.balls==b)&(d.strikes==k))
q=np.nanquantile(p.v,[.2,.4,.6,.8]); print('speed fifths cut at',q.round(1)); p['f5']=np.where(p.v.isna(),-1,np.searchsorted(q,p.v)); B['f5']=np.where(B.v.isna(),-1,np.searchsorted(q,B.v))
for i in range(5): row('speed, fifth %d'%(i+1),lambda d,i=i:d.f5==i); row('... full count, 1 out',lambda d,i=i:(d.f5==i)&d.full&(d.outs==1)); row('... not a full count',lambda d,i=i:(d.f5==i)&~d.full)
for a,b,n in ((1,3,'innings 1 to 3'),(4,6,'4 to 6'),(7,9,'7 to 9'),(10,99,'extra')): row(n,lambda d,a=a,b=b:(d.inn>=a)&(d.inn<=b))
for a,b,n in ((-99,-4,'behind by 4 or more'),(-3,-2,'behind by 2 or 3'),(-1,-1,'behind by 1'),(0,0,'level'),(1,1,'ahead by 1'),(2,3,'ahead by 2 or 3'),(4,99,'ahead by 4 or more')): row(n,lambda d,a=a,b=b:(d['lead']>=a)&(d['lead']<=b))
row('7th on, within 1',lambda d:(d.inn>=7)&(d['lead'].abs()<=1))
print('\nSPREAD, 10th 50th 90th (seen | chance alone, everyone alike | beneath the noise, one sd)')
def spread(d,k,least,n):
    g=d.groupby(k).go.agg(['sum','size']); g=g[g['size']>=least]; r=100*g['sum']/g['size']; m=g['sum'].sum()/g['size'].sum(); z=[np.percentile(100*rng.binomial(g['size'].astype(int),m)/g['size'],[10,50,90]) for _ in range(200)]; nv=np.mean(1e4*m*(1-m)/g['size']); sd=np.sqrt(max(0,r.var()-nv)); print('  %-44s %4d | %s | %s | %.1f'%(n,len(g),' '.join('%.1f'%x for x in np.percentile(r,[10,50,90])),' '.join('%.1f'%x for x in np.mean(z,0)),sd))
B['cy'],p['cy']=[d.club+d.y.astype(str) for d in (B,p)]; B['ry'],p['ry']=[d.w1+d.y.astype(str) for d in (B,p)]
for d,t,a,b in ((p,'pitches',1,150),(B,'balls in play',1,40)): 
    spread(d,'club',1,t+', clubs, three years'); spread(d,'cy',1,t+', club-seasons'); spread(d,'home',1,t+', home parks, visitors batting' if 0 else t+', home parks'); spread(d,'ry',b,t+', runner-seasons of %d up'%b); spread(d[~d.full],'club',1,t+', clubs, not a full count'); spread(d[d.full&(d.outs==1)],'club',1,t+', clubs, full count, 1 out'); spread(d[~d.full],'ry',b,t+', runner-seasons of %d up, not a full count'%b)
c=B.groupby(['club','y']).go.mean().unstack(); print('  club from year to year, in play: %.2f %.2f'%(c[2024].corr(c[2025]),c[2025].corr(c[2026])))
# what the mark misses: a man who goes on a swing and a miss is always in the codes (stolen, caught); on a ball met only the mark tells
print('\nWHAT THE MARK MISSES: going of 100 by what became of the pitch: ball | called | swing and miss | foul | in play. On a miss the steal itself is in the codes, so the mark is nearly whole there.')
def by(n,d): print('  %-30s '%n+' | '.join('%5.2f (%.2f)'%(100*x.go.mean(),er(x)) if len(x) else '-' for x in (d[(d.res==r)&~d.bunt] for r in ('ball','called','miss','foul','play'))))
for n,f in (('not a full count',~p.full),('... under two strikes',~p.full&(p.strikes<2)),('... two strikes',~p.full&(p.strikes==2)),('full, first alone, 0 out',p.full&(p.outs==0)&(p.occ==1)),('full, first alone, 1 out',p.full&(p.outs==1)&(p.occ==1)),('full, first and third, 1 out',p.full&(p.outs==1)&(p.occ==5)),('full, first and second, 1 out',p.full&(p.outs==1)&(p.occ==3)),('full, bases full, 1 out',p.full&(p.outs==1)&(p.occ==7))): by(n,p[f])
q=p[p.full&(p.occ==1)&(p.res=='miss')]; print('  full, first alone, swing and miss: steal or caught in the codes, of 100: 0 out %.1f, 1 out %.1f; marked %.1f, %.1f'%(*[100*q[q.outs==o].s2.mean() for o in (0,1)],*[100*q[q.outs==o].go.mean() for o in (0,1)]))
# steal or hit-and-run
print('\nSTEAL OR HIT-AND-RUN (first alone or first and third, not a full count, bunts out): of 100 pitches with the man going, the batter swung; what batters swing at in the same counts, outs and men on with nobody going')
d=p[~p.full&p.occ.isin([1,5])&~p.bunt&(p.res!='hbp')].copy(); d['sw']=d.res.isin(['miss','foul','play'])*1; k=['balls','strikes','outs','occ','y']; u=d[d.go==0].groupby(k).sw.mean().rename('exp'); g=d[d.go==1].join(u,on=k)
def hr(n,x): 
    s,e_=x.sw.mean(),x.exp.mean(); t=x[x.sw==0]; h=max(0,(s-e_)/(1-e_)); print('  %-14s %5d going: swung %.1f, others %.1f, so at least %.1f of 100 goes are swings called for; at most %.1f. In play while going: %d; contact of swings %.1f (nobody going %.1f)'%(n,len(x),100*s,100*e_,100*h,100*s,(x.res=='play').sum(),100*x[x.sw==1].res.ne('miss').mean(),100*d[(d.go==0)&(d.sw==1)].res.ne('miss').mean()))
hr('all',g)
for y,x in g.groupby('y'): hr(str(y),x)
for i,(b,k_) in enumerate([(b,k_) for b in range(4) for k_ in range(3) if (b,k_)!=(3,2)]): hr('%d-%d'%(b,k_),g[(g.balls==b)&(g.strikes==k_)])
