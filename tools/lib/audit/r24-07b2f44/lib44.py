# 7b2f44 (713): MLB's caught balls with seconds in the air (worked out by the engine's flight), ours with every runner's race, and the race worked again on paper. Counts only.
import os,sys,json,subprocess,glob; H_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H_+'/../r24-07b2f37']; from lib37 import *
Q='la ev who outs bases db1 db2 db3 go1 go2 go3 tc last'.split(); S='g s0 v0 v read thr own'.split(); INF=(1,3,4,5,6); BANDS=(('under .8 s',0,.8),('.8 to 1.2',.8,1.2),('1.2 up',1.2,99)); LA=(('under 10',-99,10),('10 to 25',10,25),('25 up',25,99))
AC,TAG,SD=20.,.12,.07
def mlb44():
    p=W+'m44.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    m=pd.read_pickle(W+'m41.pkl'); d=pd.concat([pd.read_csv(f,encoding='utf-8-sig',usecols='game_pk at_bat_number hc_x hc_y hit_distance_sc events'.split(),low_memory=False) for f in sorted(glob.glob(W+'bip/bip-*.csv'))]); d=d[d.events.notna()].drop_duplicates(['game_pk','at_bat_number'],keep='last').drop(columns='events')
    n=len(m); m=m.merge(d,left_on=['gp','ab'],right_on=['game_pk','at_bat_number'],how='left'); assert len(m)==n
    sp=np.degrees(np.arctan2(m.hc_x-125.42,198.27-m.hc_y)); I=[[None if pd.isna(x) else float(x) for x in r] for r in zip(m.ev,m.la,sp.fillna(0),m.hit_distance_sc)]
    json.dump(I,open(W+'fin44.json','w')); subprocess.run(['node',H_+'/../r24-07b2x/flight644.js',W+'c44',W+'fin44.json',W+'fout44.json'],check=True,env=dict(os.environ,LEVERS=open(W+'arms/t14.json').read()))
    m['tc']=pd.to_numeric(pd.Series(json.load(open(W+'fout44.json')),index=m.index),errors='coerce'); m['db']=m.db1|m.db2|m.db3; m.to_pickle(p); return m
def ours44(a):
    L=[]
    for s in SE:
        f=W+'s31/%s-%d.f32'%(a,s); d=pd.DataFrame(np.fromfile(f+'.q41','f4').reshape(-1,13),columns=Q).astype(float); x=np.fromfile(f+'.s44','f4').reshape(-1,21); assert len(x)==len(d)
        for i in range(3):
            for j,c in enumerate(S): d[c+str(i+1)]=x[:,7*i+j].astype(float)
        d['y']=s; L.append(d)
    d=pd.concat(L,ignore_index=True); d['who']=(d.who+1).astype(int); b=d.bases.astype(int)
    for k in (1,2,3): d['on%d'%k]=(b&(1<<(k-1)))>0; d['db%d'%k]=d['db%d'%k]>0
    d['db']=d.db1|d.db2|d.db3; return d
def sh(d,c='db'):
    if not len(d): return 0,0,[]
    q=d[c].values*1.; p=q.mean(); ys=sorted(d.y.unique()); v=[q[(d.y==y).values].mean() for y in ys]; return 100*p,100*max(np.sqrt(p*(1-p)/len(d)),np.std(v,ddof=1)/np.sqrt(len(v)) if len(v)>1 else 0),[100*x for x in v]
Z=(np.arange(21)+.5)/21; from scipy.stats import norm; Z=np.clip(norm.ppf(Z),-2.5,2.5)
runT=lambda d,v:np.where(d<=v*v/(2*AC),np.sqrt(2*np.maximum(d,0)/AC),v/AC+(d-v*v/(2*AC))/v)
def split(X,d,v): return np.maximum(0,np.interp(d,X['ft'],X['t'])+np.interp(d,X['ft'],X['v'])*(v-X['at']))
def back(F,s,v0,v):
    v0=np.minimum(v0,v); t,e=v0/AC,s+v0*v0/(2*AC); return t+(split(F['split'],e,v) if F.get('split') else .3+np.maximum(e/(.8*v),runT(e,v)))
def chances(d,F):   # each runner's chance of being doubled off, alone; F = BALL.off ({} = t14's own rule)
    tc=d.tc.values; inf=d.who.isin(INF+(2,)).values; la=d.la.values; P=[]
    for i,at in ((1,.55),(2,0.),(3,.55)):
        s0,v0,v,rd,thr,own=[d[c+str(i)].values for c in S[1:]]; go=d['g%d'%i].values==1; on=d['on%d'%i].values
        rc=inf&(la<25) if F.get('race') else inf&(la>=10)&(la<25); p=np.zeros(len(d)); z=Z[None,:]
        if 'after' in F: to=np.maximum(.15,np.minimum(F.get('sure',99),tc[:,None]+F['after']+F.get('sd',0)*z))
        else: to=np.minimum(tc[:,None],np.maximum(.15,at+.3*z))
        ball=np.minimum(thr,own); tb=to+back(F,s0,v0,v)[:,None]; q=1/(1+np.exp((ball[:,None]+TAG-tb)/SD)); q=np.where(ball[:,None]<tb+.6,q,0).mean(1); k=on&~go&rc; p[k]=q[k]
        if 'look' in F: o=np.minimum(F['look'],tc+F.get('after',0)); sl=v/F['brake']; a=np.minimum(s0+v*(np.maximum(0,o)+sl/2),88); tb=o+sl+back(F,a,0*a,v)
        else: a=np.minimum(s0+v*np.maximum(0,tc-rd),88); tb=tc+.3+runT(a,v)
        q=np.where(thr<tb+.6,1/(1+np.exp((thr+TAG-tb)/SD)),0); k=on&go; p[k]=q[k]; P.append(p)
    return np.array(P)
some=lambda P:1-np.prod(1-P,0)
