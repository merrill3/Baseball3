# The owner's question (Dec 23): does adding a pitch make a pitcher's OLD pitches harder to hit? MLB only.
# Rules set before any result: pairs of back-to-back seasons, 300+ pitches in each. Old pitch: 5 %+ of use in both. Added: a type at 5 %+
# now, under 1 % before, and NOT a renamed one (over 2.5 mph or 4 in of break from every pitch thrown before). Nobody who dropped a pitch
# (5 %+ to under 1 %) counts on either side. Compared: nothing added, nothing dropped.
# Outcome: whiffs a swing and runs saved per 100, each against the same type, batter's side, count, role and season.
# Main read: change regressed on "added", with last season's own value, and the old pitch's change in speed, ride and run held. Pitchers resampled.
import pandas as pd,numpy as np,glob,sys
from concurrent.futures import ProcessPoolExecutor as P
C=['game_pk','inning_topbot','at_bat_number','pitch_number','pitcher','p_throws','pitch_type','stand','balls','strikes','description','delta_run_exp','release_speed','pfx_x','pfx_z']
W={'swinging_strike','swinging_strike_blocked','foul_tip','missed_bunt'}; S=W|{'foul','hit_into_play'}
def f(a):
    y,c=a; d=pd.concat([pd.read_csv(p,sep='\t',usecols=C) for p in glob.glob(f'/root/b3-audit/{c}/pitches-{y}*.tsv.gz')])
    d['t']=d.pitch_type.replace({'KC':'CU','SV':'CU','FO':'FS'}); d=d[d.t.isin(['FF','SI','FC','SL','ST','CU','CH','FS'])]
    st=d.sort_values(['at_bat_number','pitch_number']).groupby(['game_pk','inning_topbot']).pitcher.first().rename('s').reset_index(); d=d.merge(st)
    d['rp']=~((d.pitcher==d.s).groupby(d.pitcher).transform('mean')>.5); n=d.groupby('pitcher').t.transform('size'); d=d[n>=300].copy()
    d['h']=d.pfx_x*12*np.where(d.p_throws=='R',-1,1); d['v']=d.pfx_z*12; g=['t','stand','balls','strikes','rp']
    d['r']=-d.delta_run_exp.fillna(0)*100; d['r']-=d.groupby(g).r.transform('mean')
    s=d[d.description.isin(S)].copy(); s['w']=s.description.isin(W)*100.; s['w']-=s.groupby(g).w.transform('mean'); d['w']=s.w
    a=d.groupby(['pitcher','rp','t']).agg(n=('r','size'),r=('r','mean'),ns=('w','count'),w=('w','mean'),sp=('release_speed','mean'),h=('h','mean'),v=('v','mean')).reset_index()
    a['u']=a.n/a.groupby('pitcher').n.transform('sum'); a['y']=y; return a
def pairs(A,y):
    a=A[A.y==y]; b=A[A.y==y+1]; o=[]
    for p in set(a.pitcher)&set(b.pitcher):
        x=a[a.pitcher==p].set_index('t'); z=b[b.pitcher==p].set_index('t'); ux=lambda t:x.u.get(t,0); uz=lambda t:z.u.get(t,0)
        T=set(x.index)|set(z.index); new=[t for t in T if uz(t)>=.05 and ux(t)<.01]; drop=[t for t in T if ux(t)>=.05 and uz(t)<.01]
        if drop: continue
        real=[t for t in new if all(abs(z.sp[t]-q.sp)>2.5 or np.hypot(z.h[t]-q.h,z.v[t]-q.v)>4 for k,q in x[x.u>=.01].iterrows())]
        if new and not real: continue
        for t in T:
            if ux(t)>=.05 and uz(t)>=.05 and x.ns[t]>=20 and z.ns[t]>=20:
                o.append(dict(p=p,y=y,t=t,add=len(real)>0,dose=sum(uz(k) for k in real),k0=(x.u>=.03).sum(),rp=z.rp[t],w0=x.w[t],r0=x.r[t],dw=z.w[t]-x.w[t],dr=z.r[t]-x.r[t],
                    ds=z.sp[t]-x.sp[t],dv=z.v[t]-x.v[t],dh=z.h[t]-x.h[t],du=z.u[t]-x.u[t],mw=1/(1/x.ns[t]+1/z.ns[t]),mr=1/(1/x.n[t]+1/z.n[t])))
    return o
def ci(D,y,b0,wt,x='add',held=True,B=400):
    # weighted least squares from each pitcher's own sums, so a resample is only a re-weighting (same estimate, fast)
    T=pd.get_dummies(D.t).values.astype(float); X=np.column_stack([D[x].astype(float),T,D[b0]]+([D.ds,D.dv,D.dh,D.ds**2,D.dv**2,D.dh**2] if held else [])).astype(float)
    w=D[wt].values; code,u=pd.factorize(D.p); k=X.shape[1]; XX=np.zeros((len(u),k,k)); XY=np.zeros((len(u),k))
    np.add.at(XX,code,X[:,:,None]*X[:,None,:]*w[:,None,None]); np.add.at(XY,code,X*(w*D[y].values)[:,None]); r=np.random.default_rng(1)
    def one(c): return np.linalg.lstsq(np.tensordot(c,XX,1),c@XY,rcond=None)[0][0]
    b=[one(np.bincount(r.integers(0,len(u),len(u)),minlength=len(u)).astype(float)) for _ in range(B)]
    return "%+.2f [%+.2f, %+.2f]"%(one(np.ones(len(u))),*np.percentile(b,[2.5,97.5]))
if __name__=='__main__':
    J={'v2':[(2024,'cache'),(2025,'cache'),(2026,'cache')],'v3':[(2021,'cache-v3'),(2022,'cache-v3'),(2023,'cache-v3')]}[sys.argv[1]]
    with P(3) as e: A=pd.concat(e.map(f,J))
    D=pd.DataFrame(pairs(A,J[0][0])+pairs(A,J[1][0])); n=lambda q:f"{q.groupby(['p','y']).ngroups} pitchers' winters, {len(q)} old pitches"
    print(sys.argv[1],'| added:',n(D[D['add']]),'| nothing changed:',n(D[~D['add']]),'| new pitch thrown %.0f %% of the time'%(100*D[D['add']].drop_duplicates(['p','y']).dose.mean()))
    print(' before, added less rest: whiffs %+.2f, runs %+.2f'%tuple(np.average(D[D['add']][a],weights=D[D['add']][m])-np.average(D[~D['add']][a],weights=D[~D['add']][m]) for a,m in (('w0','mw'),('r0','mr'))))
    for nm,h in (('MAIN, movement and speed held',True),('not held',False)): print(f' {nm}: whiffs',ci(D,'dw','w0','mw',held=h),'| runs saved per 100',ci(D,'dr','r0','mr',held=h))
    Q=D[(D.ds.abs()<.8)&(np.hypot(D.dv,D.dh)<1.5)]; print(' only old pitches that hardly changed',f"({Q['add'].sum()} against {(~Q['add']).sum()})",': whiffs',ci(Q,'dw','w0','mw',held=False),'| runs',ci(Q,'dr','r0','mr',held=False))
    for nm,q in (('relievers',D[D.rp]),('starters',D[~D.rp]),('had 2 or 3 pitches',D[D.k0<=3]),('had 4 or more',D[D.k0>3])): print(f' {nm}',int(q['add'].sum()),': whiffs',ci(q,'dw','w0','mw',B=200),'| runs',ci(q,'dr','r0','mr',B=200))
