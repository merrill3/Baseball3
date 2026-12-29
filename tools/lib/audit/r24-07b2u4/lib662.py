# 7b2u4: both sides' rows. MLB: 659's cells from its printed targets (r24-07b2u2/out), 661's rows from Savant's runners' tables (9 files, fetch: HANDOFF.md) with a bootstrap over runner-seasons for the errors 661 didn't print. Ours: the .st files, through 659's and 661's own code.
import sys,os,re,json,pickle; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../r24-07b2u2',H+'/../r24-07b2u3']
import numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
import lib659 as L; from lib659 import prep,rate,masks,SC,FIT,show
from concurrent.futures import ProcessPoolExecutor as Pool
NUM=r'\s*([\d.]+) +\(([\d.]+)\)'
def mlbcells():       # {(base, cell): (value, error, by year, 0)}: 659's 24 cells, the three in all; third by score and the 21 from the read rows
    r={}; t=open(H+'/../r24-07b2u2/out/targets.txt').read().split('LESS THE TRIES')[1]
    for l in t.split('\n'):
        m=re.match(r'  (second|third) +(.*?) *\|'+NUM+r'((?: [\d.]+)+) *\|',l)
        if m: r[m[1],m[2]]=(float(m[3]),float(m[4]),[float(x) for x in m[5].split()],0)
    s=open(H+'/../r24-07b2u2/out/read.txt').read(); R=lambda x:re.search(r'MLB'+NUM,x)
    b=s.split('do they multiply?)\n')[1].split('of 21')[0].split('\n')[:21]
    for l,k in zip(b,[(i,j) for i in range(3) for j in range(7)]): m=R(l); r['x21',k]=(float(m[1]),float(m[2]),[],0)
    b=s.split('\nthird by score\n')[1].split('\n')[:14]
    for j,l in enumerate(b): m=R(l); r['third',('score ' if j<7 else '7th on, ')+SC[j%7]]=(float(m[1]),float(m[2]),[],0)
    return r
FIT3=[('third','score '+s) for s in SC]; CELLS=FIT+FIT3
from lib661 import tab,speed,bn,spd
def run(t,v): tA=v/20; return np.where(t<=tA,10*t*t,v*v/40+v*(t-tA))
def resid(d,c,w): V=np.column_stack([np.ones(len(d)),d.v-27.5]); s=w.values.astype(float)**.5; return d[c].values-V@np.linalg.lstsq(V*s[:,None],d[c].values*s,rcond=None)[0]
def runners(o,feet,q=1):      # part4.py's ours(q), from one season's or more O; feet: STEAL.feet, the lead and jump he has on a try
    P=o['P']; occ=(1,) if q==1 else (2,3); p=P[P.occ.isin(occ)]; r='r%d'%q
    g=p.groupby([r,'y']).agg(n_init=('b','size'),v=('v%d'%q,'mean'),j=('j%d'%q,'mean')).reset_index().rename(columns={r:'id'}); T=o['T']
    T=o.get('Tall',T); t=T[(T.base==q)&T.occ.isin(occ)&(T.onpitch==1)].groupby(['who','y']).agg(t=('out','size'),n_cs=('out','sum')).reset_index().rename(columns=dict(who='id'))
    g=g.merge(t,on=['id','y'],how='left').fillna(dict(t=0,n_cs=0)); u=np.log(g.j/.12)/np.log(.8); g['u']=u; g['H1']=(12,18)[q-1]+u; g['T1']=(12,18)[q-1]+feet*u; g['TG']=(3,7)[q-1]+run(1.05-(.12+feet*(g.j-.12)),g.v); return g
def who(a,both,extra=True):   # 661's rows from a table of runner-seasons (n_init, t, n_cs, v, H1, HG for MLB). both: MLB's gain on Hold pitches too
    Q=a[(a.n_init>=162)&a.H1.notna()&(a.HG.notna() if both else True)]; r={}; x=100*Q.t/Q.n_init
    for p in (10,50,90): r['tries %d'%p]=np.percentile(x,p)
    cu=np.quantile(Q.v,[1/3,2/3]); i=np.digitize(Q.v,cu,right=True)
    for k in range(3): r['tries third %d'%(k+1)]=100*Q.t[i==k].sum()/Q.n_init[i==k].sum()
    r['gap']=np.log(r['tries third 3']/r['tries third 1']); r['vgap']=Q.v[i==2].mean()-Q.v[i==0].mean()
    if extra:
        V=spd(Q.v); _,s0,_,se=bn(Q.t,Q.n_init,V); X=[V,(Q.H1-Q.H1.mean()).values[:,None]]+([(Q.HG-Q.HG.mean()).values[:,None]] if both else []); _,s1,_,s1e=bn(Q.t,Q.n_init,np.hstack(X)); r['habit']=s0; r['habit e']=se[-1]; r['share']=100*(1-s1*s1/s0/s0)
    return r
def caught(a):                # ours: men caught, from the tries' own lead and gain
    e=a[a.t>0]; m0=e.n_cs.sum()/e.t.sum(); V=np.column_stack([np.ones(len(e)),e.v-27.5]); _,s,_,se=bn(e.n_cs,e.t,V,.2); r={'spread':100*s*m0*(1-m0),'spread e':100*se[-1]*m0*(1-m0)}
    vv=e.v.repeat(e.t.astype(int)); i=np.digitize(e.v,np.quantile(vv,[1/3,2/3]))
    for k in range(3): r['out third %d'%(k+1)]=100*e.n_cs[i==k].sum()/e.t[i==k].sum(); r['out third %d e'%(k+1)]=cnt(r['out third %d'%(k+1)],e.t[i==k].sum())
    g=e.assign(x=resid(e,'TG',e.t)); g=g[g.t>=5].sort_values('x'); c=np.minimum((g.t.cumsum()/g.t.sum()*3).astype(int),2)
    for k in range(3): m=(c==k).values; r['gain third %d'%(k+1)]=100*g.n_cs[m].sum()/g.t[m].sum(); r['gain third %d e'%(k+1)]=cnt(r['gain third %d'%(k+1)],g.t[m].sum())
    w=e.t.values.astype(float); y=(100*e.n_cs/e.t).values; e=e.assign(T2=e.T1+e.TG); x=resid(e,'T2',e.t); r['foot']=(w*x*y).sum()/(w*x*x).sum(); r['foot e']=(m0*(1-m0)*1e4/(w*x*x).sum())**.5
    z=a[(a.n_init>=162)&(a.t>=5)]; z=z.assign(T2=z.T1+z.TG); r['release']=resid(z,'T2',z.t).std(); r['all out']=100*m0; return r
def cnt(p,n): return (max(p*(100-p),1)/n)**.5
def _z(f): return pd.read_csv(f,sep='\t',header=None,names=['who','z'],dtype={'who':str}) if os.path.exists(f) else None
def season(a):                # one season -> its cells' sums and runners, saved small
    D,arm,s=a; f='%s/%s-%d.pk'%(D,arm,s)
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    P,C,T=L._one('%s/%s-%d.st'%(D,arm,s),s); o=prep(dict(P=P,C=C,T=T,S=(s,))); z=dict(C=o['C'][['y','base','who','v','outs','sc','late','left','tr','o','occ','club','pa']],T=o['T'][['y','base','who','v','outs','sc','late','left','out','occ']],Tall=o['Tall'][['y','base','who','v','out','code','occ','onpitch','outs','lead','inn','left']],P=P[['y','occ','b','r1','r2','v1','v2','j1','j2']]); pickle.dump(z,open(f,'wb')); return z
def ours(D,arm,S):
    with Pool(4) as p: z=list(p.map(season,[(D,arm,s) for s in S]))
    return dict({k:pd.concat([x[k] for x in z],ignore_index=True) for k in z[0]},S=tuple(S))
def cells(o):                 # 659's fitted(), third's score and the 21
    r=L.fitted(o); c=o['C'][o['C'].base==2]; m=masks(c)
    for k in m:
        if ('third',k) not in r: r['third',k]=rate(c.y[m[k]],c.tr[m[k]],o['S'])
    c=o['C'][o['C'].base==1]
    for i in range(3):
        for j in range(7): q=(c.outs==i)&(c.sc==j); r['x21',(i,j)]=rate(c.y[q],c.tr[q],o['S'])
    return r
WHO=['tries 10','tries 50','tries 90','tries third 1','tries third 2','tries third 3','habit','share','gap','vgap']; CAUGHT=['spread','foot','out third 1','out third 2','out third 3','gain third 1','gain third 2','gain third 3','release','all out']
def _w(a): return dict(who(a,False),**caught(a))
def reader(o,feet):           # 661's rows: {row: (value, error (the four seasons' or its own, the larger), by season)}
    a=runners(o,feet); S=o['S']
    with Pool(4) as p: z=list(p.map(_w,[a]+[a[a.y==s].reset_index(drop=True) for s in S]))
    r={}
    for k in WHO+CAUGHT: b=[x[k] for x in z[1:]]; r[k]=(z[0][k],max(np.std(b,ddof=1)/len(S)**.5,z[0].get(k+' e',0)),b)
    return r
P4=dict(spread=(5.6,.9),foot=(-2.48,1.02),release=(.93,0))
P4.update({'out third 1':(24.3,.8),'out third 2':(21.2,.8),'out third 3':(18.9,.7),'gain third 1':(24.8,.9),'gain third 2':(20.6,.8),'gain third 3':(15.5,.7)})
def _bs(a): d,s=a; rng=np.random.default_rng(s); ids=d.id.unique(); ix={k:v for k,v in d.groupby('id').indices.items()}; k=np.concatenate([ix[i] for i in rng.choice(ids,len(ids))]); return who(d.iloc[k].reset_index(drop=True),True)
def mlbwho(n=200):            # 661's who-tries rows with a bootstrap's error, runners drawn whole (their seasons together); saved to out/mlbwho.json
    f=H+'/out/mlbwho.json'
    if not os.path.exists(f):
        a=tab('run','2B'); a['t']=a.n_sb+a.n_cs; h=tab('run','2B','Hold')[['id','y','n_init','L1','G']].rename(columns=dict(n_init='nh',L1='H1',G='HG')); a=a.merge(h,on=['id','y'],how='left'); a['v']=[speed(i,y) for i,y in zip(a.id,a.y)]; a=a[a.v.notna()].reset_index(drop=True); r=who(a,True)
        with Pool(4) as p: b=pd.DataFrame(list(p.map(_bs,[(a[['id','y','t','n_init','v','H1','HG']],s) for s in range(n)])))
        b[WHO].to_json(H+'/out/mlbwho-draws.json',double_precision=4); json.dump({k:[round(float(r[k]),4),round(float(b[k].std()),4)] for k in WHO},open(f,'w'),indent=0)
    return {k:tuple(v) for k,v in json.load(open(f)).items()}
def mlbrows(): return dict(mlbwho(),**P4)
