# 7b2s part 4: a man on first alone, not going: what else keeps "a runner only" lower in MLB.   python3 -I -W ignore left.py > out/left.txt      (after behind.py; lead pages as r24-07b2z/HANDOFF.md says). Written after beside2.txt and the codes' counts were seen.
import pandas as pd,numpy as np,json,re,os
H=os.path.dirname(os.path.abspath(__file__)); c=pd.read_pickle('/root/w/s/c.pkl'); rng=np.random.default_rng(3)
def er(v,g): d=pd.DataFrame(dict(v=np.asarray(v,float),g=np.asarray(g))).groupby('g').v.agg(['sum','size']).values; i=rng.integers(0,len(d),(300,len(d))); s=d[i].sum(1); return (s[:,0]/s[:,1]).std()
h=c.e.str.split('.').str[0].str.split('/').str[0]; mod=c.e.str.split('.').str[0]
c['air']=mod.str.contains(r'/(?:L|P|F|BP|IF)')&c.w.isin(['batter only','double play']); c['rev']=(c.w=='double play')&h.str.match(r'\d*3?\(B\)|3\(B\)')&~c.air; c['un']=(c.w=='batter only')&h.eq('3')&~c.air; c['who']=pd.to_numeric(h.str[0],errors='coerce').fillna(0)
x=c[(c.occ==1)&(c.go==0)].copy(); N=len(x); P=lambda m:'%5.2f (%.2f)'%(100*m.mean(),100*er(m,x.game_pk))
print('MLB, first alone, nobody going: chances',N,'\nOF 100 CHANCES (error)'); bo=x.w=='batter only'; ro=x.w=='runner only'; dp=x.w=='double play'
print('  the batter only',P(bo),'; a runner only',P(ro),'; double play',P(dp))
for n,m in (('caught in the air (a low liner)',bo&x.air),('the first baseman on his own bag, alone',x.un),('... had it under 70 mph',x.un&(x.ev<70)),('the pitcher or catcher threw to first',bo&~x.air&x.who.isin([1,2])),('the other infielders, under 70 mph',bo&~x.air&~x.un&x.who.isin([3,4,5,6])&(x.ev<70)),('the other infielders, 70 to 85',bo&~x.air&~x.un&x.who.isin([3,4,5,6])&(x.ev>=70)&(x.ev<85)),('the other infielders, 85 up',bo&~x.air&~x.un&x.who.isin([3,4,5,6])&(x.ev>=85)),('every slow roller, under 70, whoever had it',bo&~x.air&(x.ev<70))): print('  batter only: %-46s'%n,P(m))
print('  double play: first out at first, then the runner (tag or throw to second)',P(x.rev),'; caught in the air and doubled off',P(dp&x.air),'; second, then first',P(dp&~x.rev&~x.air))
# beside ours: per 100 chances, by who and by speed. Ours: hbq, seeds 603 to 606 (../r24-07b2q/out/beside2.txt: plays the infield had, errors out); K turns plays into chances
t=open(H+'/../r24-07b2q/out/beside2.txt').read(); a=t[:t.index('ON 1 by outs')]; R=re.findall(r'^(\S+)\s+hbq\s+(\d+) \| home\s+\S+ third\s+\S+ second\s+(\S+) first\s+(\S+) none\s+(\S+) \| two\s+(\S+)',a[a.index('ON 1 by who'):],re.M); tot=sum(int(r[1]) for r in R if len(r[0])==1)
g=x[(bo|ro|dp)&~x.air].copy(); K=100*len(g)/N; KO=69.1-2.6   # ours: 69.1 of 100 chances end in an out (hbfw, 585 to 590); about 2.6 of them caught in the air: reckoned from its two tables, not counted
print('\nBY WHO HAD IT AND BY SPEED, of 100 chances: at second only | two outs | the batter only (grounders, errors out). MLB %.1f such plays in 100 chances, ours about %.1f (reckoned).  MLB | ours (hbq) | ours less MLB || of 100 throws to second, two made: MLB, ours'%(K,KO)); T=np.zeros(3)
for b,n,s,f,z,two in R:
    n,s,f,two=int(n),float(s),float(f),float(two); u=KO*n/tot; o=np.array([u*(s-two)/100,u*two/100,u*f/100])
    if len(b)==1: m=g.who==int(b)
    else: lo,hi=map(int,b.split('-')); m=(g.ev>=lo)&(g.ev<hi)
    y=g[m]; q=100/N*np.array([(y.w=='runner only').sum(),(y.w=='double play').sum(),(y.w=='batter only').sum()]); T+=(o-q) if len(b)==1 else 0; r2=y[~y.rev]
    print('  %-7s %s | %s | %s || %4.1f %4.1f'%({'1':'pitcher','2':'catcher','3':'first','4':'second','5':'third','6':'short'}.get(b,b+' mph'),' '.join('%5.2f'%v for v in q),' '.join('%5.2f'%v for v in o),' '.join('%+5.2f'%v for v in o-q),100*(r2.w=='double play').sum()/r2.w.isin(['double play','runner only']).sum(),100*two/s if s else 0))
print('  all, ours less MLB:',' '.join('%+.2f'%v for v in T))
# like for like: does the thing move "a runner only" once the ball, the outs and the men's speed are level
LV={k:sorted(x[k].unique()) for k in ('outs','evb','dirb','vb','rb','lab')}; X=np.column_stack([np.ones(N)]+[(x[k]==v).values*1. for k,vs in LV.items() for v in vs[1:]])
def eff(m,keep=None):
    k=np.ones(N,bool) if keep is None else keep.values; A=np.column_stack([X[k],m.values[k].astype(float)]); o=[]; gp=x.game_pk.values[k]
    for w in ('double play','runner only','batter only','hit'):
        y=(x.w==w).values[k]*100.; Q=np.linalg.pinv(A.T@A); b=Q@A.T@y; r=(y-A@b)[:,None]*A; S=pd.DataFrame(r).groupby(gp).sum().values; V=Q@(S.T@S)@Q; o.append('%+.1f (%.1f)'%(b[-1],V[-1,-1]**.5))
    return ' '.join(o)
print('\nLIKE FOR LIKE, of 100 such chances: double play, a runner only, the batter only, hit (error by games); share of the chances')
f=-x['diff']  # the fielding side's lead
for n,m in (('7th on, fielders ahead by 2 or more',(x.inning>=7)&(f>=2)),('7th on, fielders ahead by 4 or more',(x.inning>=7)&(f>=4)),('7th on, within a run',(x.inning>=7)&(f.abs()<=1)),('a full count, nobody marked',x.full),('one out against none (its own column out)',None)):
    if m is None: continue
    print('  %-40s %5.1f of 100 | %s | moves a runner only by %+.2f of 100 chances'%(n,100*m.mean(),eff(m),m.mean()*float(eff(m).split(') ')[1].split(' ')[0])))
L=[]
for y in (2024,2025,2026): t=open('/root/w/lead/lead-%d-2B-Hold.html'%y).read(); L.append(pd.DataFrame(json.JSONDecoder().raw_decode(t[t.find('const data = [')+13:])[0]).assign(y=y))
L=pd.concat(L); print('  lead page columns:',[k for k in L.columns if 'lead' in k.lower() or 'n_' in k.lower()][:14])
k1=[k for k in L.columns if 'primary' in k.lower() and 'lead' in k.lower()][0]; k2=[k for k in L.columns if 'secondary' in k.lower() and 'lead' in k.lower()][0]; ids=[k for k in L.columns if k in('player_id','runner_id','entity_id','id')][0]; L[ids]=L[ids].astype(int); L=L.drop_duplicates([ids,'y'])
for k in (k1,k2):
    v=pd.to_numeric(L[k],errors='coerce'); d=x[['on_1b','y']].merge(pd.DataFrame(dict(on_1b=L[ids].astype(float),y=L.y,v=v)),on=['on_1b','y'],how='left').v; d.index=x.index; ok=d.notna(); print('  a foot more of %-24s seen %.0f of 100 chances; 10th 50th 90th %s | %s'%(k,100*ok.mean(),np.percentile(d[ok],[10,50,90]).round(1),eff(d.fillna(0),ok)))
print('  by the runner\'s speed, fifths (runner only, double play, batter only):',' | '.join(' '.join('%.1f'%(100*(q.w==w).mean()) for w in ('runner only','double play','batter only')) for _,q in x.groupby(pd.qcut(x.rv,5))))
