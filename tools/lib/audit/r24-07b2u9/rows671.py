# 7b2u9: the judged rows by one code for both sides, for any set of years, seasons or redrawn games. mlb(ys) reads Savant's tables (names outside the repository); ours(T) a dict of tables made by season(). Used by mlb671.py, null671.py, judge671.py.
import sys,os,json,pickle; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../r24-07b2u8',H+'/../r24-07b2u6']
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import pandas as _pd; _rc=_pd.read_csv
_pd.read_csv=lambda f,*a,**k: _pd.DataFrame(dict(player_id=[],sprint_speed=[])) if str(f).startswith('/root/w/sprint-') and not os.path.exists(f) else _rc(f,*a,**k)      # ours alone needs none of Savant's files
import emu670 as E0; from emu670 import *; _lev=E0.lev
def lev(n): f='%s/arms/l%s.json'%(os.path.dirname(os.path.abspath(__file__)),n); return dict(dict(adapt=.8,hold=0.,lead=[12.,18.],path=90.,at=1.),**json.load(open(f))) if os.path.exists(f) else _lev(n)      # this folder's arms first
E0.lev=lev
import read668 as R; from read668 import catch,slow,ols; from lib661 import wcorr,noise; import lib662 as L6; H=os.path.dirname(os.path.abspath(__file__))
JUDGED=['90th pitcher against the 10th, x','pitchers\' spread in tries against','a pitcher\'s lasting foot','gain allowed, a season and the next, r','gain on tries, right','gain on tries, left','tries against, left over right']+['caught, catchers fifth %d'%i for i in range(1,6)]+['a foot farther at the catch','distance at the catch, mean','  distance by catcher 10','  distance by catcher 50','  distance by catcher 90','runners\' spread in men caught','tries 50','tries 90','habit','share']
FIT=['caught','caught, right','caught, left',"catcher's tenth, distance and speed held",'gain on tries','slow less fast gain','out third 1','out third 2','out third 3','tries third 1','tries third 2','tries third 3','lasting gain, sd']
DIST=[k for k in JUDGED if 'distance' in k]; GAIN=JUDGED[4:6]
def hand(q,c): return q[c]-q.groupby('left')[c].transform('mean')
def r90(q,g):               # q: pitcher-seasons (t, n, left, g). tries on his gain, hand held, a normal habit left; the 90th less the 10th gain inside a hand
    q=q.reset_index(drop=True); x=hand(q,g); b,_,_,se=bn(q.t,q.n,np.column_stack([np.ones(len(q)),q.left,x])); D=np.subtract(*np.percentile(x,[90,10])); f=np.exp(b[2]*D); return f,f*se[2]*D,D
def ruler(q): return q[(q.n>=162)&(q.t>=5)&q.TG.notna()]
def spread(q): b,s,_,se=bn(q.t,q.n,np.column_stack([np.ones(len(q)),q.left])); return s,se[-1]
def pitch(q):               # q: every pitcher-season: n, t, o, left, TG
    r={JUDGED[0]:r90(ruler(q),'TG')[:2],JUDGED[1]:spread(q)}; z=[q[q.left==h] for h in (0,1)]
    for d,nm in zip(z,('right','left')): e=d[(d.t>0)&d.TG.notna()]; r['gain on tries, '+nm]=(np.average(e.TG,weights=e.t),3.9/e.t.sum()**.5); m=100*d.o.sum()/d.t.sum(); r['caught, '+nm]=(m,cnt(m,d.t.sum()))
    x=[z[h].t.sum()/z[h].n.sum() for h in (1,0)]; r[JUDGED[6]]=(x[0]/x[1],x[0]/x[1]*(1/z[0].t.sum()+1/z[1].t.sum())**.5*2**.5); m=100*q.o.sum()/q.t.sum(); r['caught']=(m,cnt(m,q.t.sum())); e=q[(q.t>0)&q.TG.notna()]; r['gain on tries']=(np.average(e.TG,weights=e.t),3.9/e.t.sum()**.5); return r
def runners_(a,both):       # a: 661's table of runner-seasons
    w=who(a,both); c=caught(a.assign(t=np.where(a.TG.notna(),a.t,0))); r={k:(w[k],0.) for k in w if k not in ('gap','vgap','habit e')}; r['habit']=(w['habit'],w['habit e']); r[JUDGED[17]]=(c['spread'],c['spread e'])
    for k in (1,2,3): r['out third %d'%k]=(c['out third %d'%k],c['out third %d e'%k])
    return r
who=L6.who; cnt=L6.cnt
def catchers(d): r=catch(d); return {k:(v[0],0.) if '  distance by' in k else v for k,v in r.items() if k in JUDGED or k in FIT}      # 670's .12 there was a guess: bootstrapped
def slowrow(d): s=slow(d); return s[0]-s[2],0.
# ---- MLB
def mtabs():
    p=tab('pit','2B'); L=tab('pit','2B','All-L')[['id','y']].assign(left=1.); p=p.merge(L,on=['id','y'],how='left').fillna({'left':0}); p['t']=p.n_sb+p.n_cs; p['o']=p.n_cs; p['n']=p.n_init; h=tab('pit','2B','Hold')[['id','y','n_init','G']].rename(columns=dict(n_init='nh',G='HG')); p=p.merge(h,on=['id','y'],how='left')
    a=tab('run','2B'); a['t']=a.n_sb+a.n_cs; h=tab('run','2B','Hold')[['id','y','n_init','L1','G']].rename(columns=dict(n_init='nh',L1='H1',G='HG')); a=a.merge(h,on=['id','y'],how='left'); a['v']=[speed(i,y) for i,y in zip(a.id,a.y)]; a=a[a.v.notna()].reset_index(drop=True)
    c=tab('cat','2B',''); c=pd.DataFrame(dict(id=c.player_id if 'player_id' in c else c.id,y=c.y,n=c.sb_attempts,cs=c.n_cs,pop=c.pop_time,dist=c.runner_distance_from_second,sp=c.seasonal_runner_speed)).dropna(); return dict(p=p,a=a,c=c)
def lastfoot(p,ys):         # 663's: men caught a foot off the base at release, read from the season beside it
    e=p[(p.t>0)&p.TG.notna()].copy(); e['T2x']=e.T1+e.TG; o=e[e.t>=3][['id','y','T2x']]; o=pd.concat([o.assign(y=o.y+k) for k in (-1,1)]).groupby(['id','y']).T2x.mean().rename('z').reset_index(); u=e.merge(o,on=['id','y']); u=u[u.y.isin(ys)]; w=u.t.values.astype(float); A=np.column_stack([np.ones(len(u)),u.left]); s=w**.5; Q=lambda x:x-A@np.linalg.lstsq(A*s[:,None],x*s,rcond=None)[0]; z=Q(u.z.values); return (w*z*100*u.o/u.t).sum()/(w*z*u.T2x).sum()
def nextr(p,ys):            # each hand's own r, weighted (663: .38); a pair counts for its first year
    q=p[(p.t>=5)&p.TG.notna()][['id','y','TG','left']]; j=q.merge(q.assign(y=q.y-1),on=['id','y'],suffixes=('','x')); j=j[j.y.isin(ys)]; g=[(np.corrcoef(d.TG,d.TGx)[0,1],len(d)) for _,d in j.groupby('left')]; return sum(a*b for a,b in g)/sum(b for _,b in g)
def mlb(M,ys):
    f=lambda d:d[d.y.isin(ys)].reset_index(drop=True); p=f(M['p']); a=f(M['a']); r=pitch(p); r.update(runners_(a,True)); r.update(catchers(f(M['c']))); r[JUDGED[2]]=(lastfoot(M['p'],ys),0.); yr=[y for y in ys if y<2026]; r[JUDGED[3]]=(nextr(M['p'],yr) if yr else np.nan,0.)
    d=a[(a.t>0)&a.TG.notna()]; r['slow less fast gain']=slowrow(pd.DataFrame(dict(n=d.t,TG=d.TG,v=d.v))); q=ruler(p); r['held']=r90(p[(p.n>=162)&p.HG.notna()],'HG')[:2]; return r
def redraw(M,rng):          # players drawn whole, their seasons together
    o={}
    for k,d in M.items():
        ix=d.groupby('id').indices; ids=rng.permutation(list(ix)); ids=rng.choice(ids,len(ids)); parts=[ix[i] for i in ids]; e=d.iloc[np.concatenate(parts)].reset_index(drop=True); e['id']=np.repeat(np.arange(len(parts)),[len(x) for x in parts]); o[k]=e
    return o
# ---- ours
def season(a):              # one season's tables, every row with its game (0..)
    D,arm,s=a; f='%s/%s-%d.t671'%(D,arm,s)
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    c,t=load(D,arm,[s]); t=E0.tries(D,arm,[s],None if arm=='who' else lev(arm),t); c['g']=pd.factorize(c.G)[0]; k=dict(); C={}
    for i,q in enumerate(zip(c.r,c.p,c.c,c.base)): C.setdefault(q,[]).append(i)
    g=[]; at=0; miss=0               # a try's game: the first chance after the last try's with the same runner, pitcher, catcher and base (his file.tr outs are after the play)
    for q in zip(t.r,t.p,t.c,t.base):
        l=C.get(q,[]); i=np.searchsorted(l,at); i=l[i] if i<len(l) else None
        if i is None: miss+=1; g.append(g[-1] if g else 0)
        else: at=i; g.append(c.g.values[i])
    t['g']=g; P,_,T=L6.L._one('%s/%s-%d.st'%(D,arm,s),s); Ta=T[T.code.isin(['SB','CS','POCS'])&T.base.isin([1,2])]; u={x:i for i,x in enumerate(pd.unique(P.gid))}; P=P[P.occ==1]; P['g']=P.gid.map(u); Ta=Ta[Ta.base==1]; Ta['g']=Ta.gid.map(u)
    z=dict(t=t,c=c[c.base==1][['y','g','p','v','left','hz']],P=P[['y','g','occ','b','r1','v1','j1']],T=Ta[['y','g','base','who','v','out','occ','onpitch']],games=(int(c.g.max())+1,len(u)),miss=miss); pickle.dump(z,open(f,'wb')); return z
def ours(Z,ft=.435,halves=20,rng=None):       # Z: a list of season()'s, or of redrawn ones (each its own y)
    t,c,P,T=[pd.concat([z[k] for z in Z],ignore_index=True) for k in ('t','c','P','T')]; k=t[t.base==1].reset_index(drop=True); rng=rng or np.random.default_rng(6700)
    q=c.groupby(['y','p']).agg(n=('v','size'),left=('left','first')).join(k.groupby(['y','p']).agg(t=('out','size'),o=('out','sum'),TG=('gain','mean'))).reset_index().fillna(dict(t=0,o=0)); r=pitch(q); m=100*T.out.mean(); r['caught']=(m,cnt(m,len(T)))
    r.update(catchers(k.groupby(['y','c']).agg(n=('out','size'),cs=('out','sum'),pop=('pop','mean'),dist=('d','mean'),sp=('v','mean')).reset_index()))
    k['pn']=pitnum(k); r['lasting gain, sd']=(lasting(k.pn.values,k.gain.values,np.ones(len(k))),.05); Q=[]
    pn,N=k.pn.values,k.pn.max()+1; left=k.groupby('pn').left.first().values.astype(float); y,x2,g=k.out.values*1.,k.T2.values,k.gain.values
    for _ in range(halves):
        h=rng.integers(0,2,len(k)); S=[[np.bincount(pn[h==i],v[h==i] if v is not None else None,N) for v in (None,y,x2,g)] for i in (0,1)]; ok=(S[0][0]>=3)&(S[1][0]>=3); n,o,a,b,ax,bx,nx,l=[np.concatenate(v) for v in zip(*[(S[i][0][ok],(S[i][1]/np.maximum(S[i][0],1))[ok],(S[i][2]/np.maximum(S[i][0],1))[ok],(S[i][3]/np.maximum(S[i][0],1))[ok],(S[1-i][2]/np.maximum(S[1-i][0],1))[ok],(S[1-i][3]/np.maximum(S[1-i][0],1))[ok],S[1-i][0][ok],left[ok]) for i in (0,1)])]
        A=np.column_stack([np.ones(len(n)),l]); sw=n**.5; z=ax-A@np.linalg.lstsq(A*sw[:,None],ax*sw,rcond=None)[0]; Q.append(((n*z*100*o).sum()/(n*z*a).sum(),wcorr(b,bx,1/(1/n+1/nx)),(100*100*.22*.78*(n*z*z).sum())**.5/abs((n*z*a).sum())))
    Q=np.array(Q).mean(0); r[JUDGED[2]]=(Q[0],Q[2]); r[JUDGED[3]]=(2*Q[1]/(1+Q[1]),.03)
    a=L6.runners(dict(P=P,T=T,Tall=T),ft); w=who(a,False); r.update({n:(w[n],w['habit e'] if n=='habit' else 0.) for n in w if n not in ('gap','vgap','habit e')}); x=k.groupby(['y','r']).agg(t=('out','size'),n_cs=('out','sum'),TG=('gain','mean'),T1=('lead','mean'),v=('v','mean')).reset_index().assign(n_init=200); cc=caught(x); r[JUDGED[17]]=(cc['spread'],cc['spread e'])
    for n in (1,2,3): v=L6.caught(a); r['out third %d'%n]=(v['out third %d'%n],v['out third %d e'%n])
    d=k.groupby(['y','r']).agg(n=('out','size'),TG=('gain','mean'),v=('v','mean')).reset_index(); r['slow less fast gain']=slowrow(d); return r
def redrawn(z,rng):          # a season with its games drawn whole, with replacement
    n=max(z['games']); w=rng.integers(0,n,n); o=dict(z)
    for k in ('t','c','P','T'):
        d=z[k]; g=d.g.values; i=np.argsort(g,kind='stable'); gs=g[i]; lo,hi=np.searchsorted(gs,w),np.searchsorted(gs,w,'right'); o[k]=d.iloc[np.concatenate([i[a:b] for a,b in zip(lo,hi)])]
    return o
