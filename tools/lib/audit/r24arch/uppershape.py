# What one SD of a hitter's attack angle does to the ball, MLB 2024-26: launch (mean, spread, shares), exit speed, squared up, pull; raw, bat speed held, bat speed + squared up held, and the same hitter a year apart (04b22 brief).  python3 -I uppershape.py [SEASONDIR ..]   MLB from ruler.py's cache; with folders, ours (Swing Path in the angle's place)
import pandas as pd,numpy as np,glob,sys,json,os; from multiprocessing import Pool
N='batter attack_angle launch_angle launch_speed bat_speed release_speed swing inplay bunt contact hc_x hc_y'.split()
def load(f):
    d=pd.read_csv(f,sep='\t',usecols=N+['stand','events'],low_memory=False)
    for c in N: d[c]=pd.to_numeric(d[c],errors='coerce')
    if sys.argv[1:]:
        P=json.load(open(glob.glob(os.path.dirname(f)+'/players-*.json')[0]))['players']; d['attack_angle']=pd.to_numeric(d.batter.map({int(k.strip('p')):v['tendencies'].get('swingPath') for k,v in P.items()}),errors='coerce'); d['release_speed']=d.release_speed.fillna(90); d['y']=f.split('/')[-2]; return d[(d.swing==1)&(d.bunt!=1)]
    d['y']=int(f.split('pitches-')[1][:4]); return d[(d.swing==1)&(d.bunt!=1)]
def fit(T,y,X):
    D=pd.get_dummies(T.y,drop_first=True).astype(float).values; T=T.astype({c:float for c in [y,*X]}); M=np.column_stack([np.ones(len(T))]+[T[c].values for c in X]+[D]); W=T.n.values.astype(float); A=np.linalg.inv(M.T@(M*W[:,None])); b=A@(M.T@(W*T[y].values)); r=T[y].values-M@b; S=np.zeros((M.shape[1],)*2)
    for i in np.unique(T.id): j=T.id.values==i; u=M[j].T@(W[j]*r[j]); S+=np.outer(u,u)
    return b[1],np.sqrt((A@S@A)[1,1])
if __name__=='__main__':
    with Pool(4) as P: d=pd.concat(P.map(load,[f for x in sys.argv[1:] for f in glob.glob(x+'/pitches-*.tsv.gz')] or [f for y in (2024,2025,2026) for f in glob.glob(f'/root/b3-audit/ruled/pitches-{y}-*.tsv.gz')]),ignore_index=True)
    b=d.bat_speed.where(d.bat_speed>=50); p=(d.inplay==1)&d.launch_angle.notna()&d.launch_speed.notna(); la,e=d.launch_angle.where(p),d.launch_speed.where(p); sh=lambda x:(100.*x).where(p)
    sp=np.degrees(np.arctan2(d.hc_x-125.42,198.27-d.hc_y))*np.where(d.stand=='R',-1,1); q=e/(1.23*b+.2116*d.release_speed)
    t=pd.DataFrame(dict(id=d.batter,y=d.y,aa=d.attack_angle.where(b.notna()),bat=b,batip=b.where(p),lm=la,neg=sh(la<0),l010=sh(la.between(0,10,'left')),l1025=sh(la.between(10,25,'left')),l2535=sh(la.between(25,35,'left')),l3550=sh(la.between(35,50,'left')),pop=sh(la>=50),ev=e,h95=sh(e>=95),h95air=sh(e>=95).where(la.between(8,40)),evair=e.where(la.between(20,40)),evlow=e.where(la<0),evpop=e.where(la>=50),eff=100*q,sq=(100.*(q>=.8)).where(q.notna()),bestla=la.where(q>=.92),pull=sh(sp>15),pullair=sh(sp>15).where(la.between(20,40)),hr=100.*d.events.eq('home_run').where(p)))
    g=t.groupby(['id','y']); a=g.mean(); a['lsd']=g.lm.std().astype(float); a['n']=g.lm.count()
    for k in (10,25,50,75,90): a[f'launch {k}th']=g.lm.quantile(k/100)
    k=t.eff.groupby([t.id,t.y]).rank(pct=True)
    for i in range(5): a[f'launch, met {i+1} of 5']=t.lm.where((k>i/5)&(k<=(i+1)/5)).groupby([t.id,t.y]).mean(); a[f'exit, met {i+1} of 5']=t.ev.where((k>i/5)&(k<=(i+1)/5)).groupby([t.id,t.y]).mean()
    a=a.reset_index(); a=a.drop(columns=[c for c in ('bat',) if sys.argv[1:] and a.bat.isna().all()]); a=a[a.n>=150].dropna(axis=1,how='all').dropna(); s=a.aa.std(); print(len(a),'hitter seasons; SD of attack angle %.2f; r with bat speed %.2f, squared up %.2f'%(s,a.aa.corr(a.bat),a.aa.corr(a.sq)))
    B=a.copy(); B['y']=B.y+1 if not sys.argv[1:] else B.y; W=a.merge(B,on=['id','y'],suffixes=('','0')); C=[c for c in a.columns if c not in('id','y','n')]; D=pd.DataFrame({c:W[c]-W[c+'0'] for c in C}); D['id'],D['y'],D['n']=W.id,W.y,2/(1/W.n+1/W.n0)
    print('per SD: %-9s %18s %18s %18s %22s'%('','raw','bat speed held','and squared up','same hitter, bat held'))
    for c in C:
        if c in('aa','bat'): continue
        r=[fit(a,c,['aa']),fit(a,c,['aa','bat'])]+[fit(a,c,['aa','bat','sq']) if c not in('sq','eff') else (np.nan,np.nan),fit(D,c,['aa','bat']) if not sys.argv[1:] else (np.nan,np.nan)]; print('%-20s'%c+' '.join('%+9.2f (%.2f)  '%(s*x,s*y) for x,y in r))
