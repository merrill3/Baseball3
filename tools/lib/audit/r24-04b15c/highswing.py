# Item 6: swings at high curves. The chain pitches there x swing x ball in play x 50+ degrees, ours beside MLB; what the swings alone make; swing by type, height and strikes.   SCR=.. PIT=.. python3 highswing.py g7:901-902,c1:901-902
import sys,os,glob,numpy as np,pandas as pd; from multiprocessing import Pool; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../r24-04b19']
from lib19 import RT,PIT; T='FF SI FC SL ST CU CH FS'.split(); HB=[1.0,1.5,2,2.5,2.9,3.2,3.6,4.2]; S=os.environ['SCR']
def load(p):
    d=pd.read_csv(p,sep='\t',usecols='pitch_type plate_x plate_z swing whiff inplay launch_angle strikes balls bunt release_speed'.split(),low_memory=False); d=d[d.bunt!=1]; d['pitch_type']=d.pitch_type.replace({'KC':'CU'}); d=d[d.pitch_type.isin(T)]
    return pd.DataFrame(dict(t=d.pitch_type.map({k:i for i,k in enumerate(T)}),px=pd.to_numeric(d.plate_x,errors='coerce'),z=pd.to_numeric(d.plate_z,errors='coerce'),sw=d.swing==1,wh=d.whiff==1,ip=d.inplay==1,la=pd.to_numeric(d.launch_angle,errors='coerce'),s=pd.to_numeric(d.strikes,errors='coerce'),b=pd.to_numeric(d.balls,errors='coerce'),v=pd.to_numeric(d.release_speed,errors='coerce')))
def mlb():
    f=S+'/m/allp.pkl'
    if not os.path.exists(f):
        with Pool(4) as p: pd.concat(p.map(load,sorted(glob.glob('/root/b3-audit/ruled/pitches-202[56]-*'))),ignore_index=True).dropna(subset=['px','z']).to_pickle(f)
    return pd.read_pickle(f)
def arm(a):
    n,r=a.split(':'); u,v=map(int,r.split('-')); r=np.concatenate([np.fromfile(f'{PIT}/{n}-{s}.rec',RT) for s in range(u,v+1)]); f=r['f']; return n,pd.DataFrame(dict(t=r['t'].astype(int),px=r['px'].astype(float),z=r['z'].astype(float),sw=(f&1)>0,wh=(f&2)>0,ip=(f&4)>0,la=r['la'].astype(float),s=r['s'].astype(int),b=r['b'].astype(int)))
M=mlb(); D=[('MLB',M)]+[arm(a) for a in sys.argv[1].split(',')]; R={}
print('curves over the plate (within .9 ft), 3.2 to 3.6 ft | per 1,000 pitches of all | swing | in play a swing | 50+ a ball in play | 50+ balls per 100,000 pitches | share of all 50+ balls, %')
for n,d in D:
    c=d[(d.t==5)&(d.px.abs()<.9)&d.z.between(3.2,3.6,inclusive='left')]; i=c[c.ip&c.la.notna()]; R[n]=(1000*len(c)/len(d),c.sw.mean(),c.ip.sum()/c.sw.sum(),(i.la>=50).mean()); p=(d.ip&(d.la>=50)).sum(); print('%-4s %.2f | %.3f | %.3f | %.3f | %.2f | %.2f  (n %d)'%(n,*R[n],1e5*(i.la>=50).sum()/len(d),100*(i.la>=50).sum()/p,len(i)))
m=R['MLB']
for n in list(R)[1:]: r=R[n]; g=np.log(np.array(r)/np.array(m)); print(n,'gap in 50+ balls off high curves x%.1f: pitches there x%.2f, swings x%.2f, in play x%.2f, launch x%.2f; share of the gap (logs) %s %%'%(np.exp(g.sum()),*np.exp(g),' '.join('%.0f'%v for v in 100*g/g.sum())))
print('does who swings matter? 50+ share if our balls in play had MLB\'s mix of strikes and height inside the band')
for n,d in D[1:]:
    f=lambda d:d[(d.t==5)&(d.px.abs()<.9)&d.z.between(3.2,3.6,inclusive='left')&d.ip&d.la.notna()]; a,b=f(M),f(d); k=lambda x:x.s.astype(int)*2+(x.z>=3.4); w=k(a).value_counts(normalize=True)/k(b).value_counts(normalize=True); print(' ',n,'%.3f as it is, %.3f reweighted'%((b.la>=50).mean(),np.average(b.la>=50,weights=k(b).map(w).fillna(0))))
print('swing share by height (over the plate), '+' '.join('%.1f'%h for h in HB[:-1])+' ft; then curves by strikes 0, 1, 2 at 2.9, 3.2, 3.6')
for i,t in enumerate(T):
    for n,d in D: q=d[(d.t==i)&(d.px.abs()<.9)]; print('  %-3s%-4s '%(t if n=='MLB' else '',n)+' '.join('%.2f'%q.sw[q.z.between(u,v,inclusive='left')].mean() for u,v in zip(HB,HB[1:]))+('  | '+' ; '.join(' '.join('%.2f'%q.sw[(q.s==s)&q.z.between(u,v,inclusive='left')].mean() for u,v in((2.9,3.2),(3.2,3.6),(3.6,4.2))) for s in(0,1,2)) if t in('CU','SL','ST','CH') else ''))
