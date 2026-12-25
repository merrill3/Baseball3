# Is it the pitch's own late drop, or its name, that makes hitters swing lower? Each type cut in five by its own drop over the last 29 ft; the centre of swings by height in each (state.md 509e).   python3 -I dropsee.py YEAR
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
W='pitch_type plate_x plate_z vy0 ay az strikes swing bunt release_speed'.split(); T='FF SI FC SL ST CU CH FS'.split(); e=np.arange(.4,4.8,.2)
def load(p): return pd.read_csv(p,sep='\t',usecols=W,low_memory=False)
with Pool(4) as p: d=pd.concat(p.map(load,sorted(glob.glob('/root/b3-audit/ruled/pitches-%s-*'%sys.argv[1]))))
for c in W[1:]: d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
d['t']=d.pitch_type.replace({'KC':'CU'}); d=d[d.t.isin(T)&(d.bunt!=1)&(d.plate_x.abs()<.9)].dropna(subset=['plate_z','vy0','ay','az']); d['k']=pd.cut(d.plate_z,e,labels=False); d=d[d.k.notna()]
d['f']=.5*abs(d.az)*29**2/(d.vy0**2-2*d.ay*(50-1.4)); f0=d[d.t=='FF'].f.mean(); rng=np.random.default_rng(1); d['h']=rng.integers(0,20,len(d))
def mid(x):
    n=np.bincount(x.k.astype(int),minlength=len(e)-1); s=np.bincount(x.k.astype(int),x.swing,len(e)-1); m=n>=25; r=s[m]/n[m]; return ((e[:-1][m]+.1)*r).sum()/r.sum()
ff=mid(d[d.t=='FF']); A,B,V=[],[],[]
print(sys.argv[1],'| by fifths of its own late drop: told lower than an average four-seamer (ft) / how much lower swings centre')
for t in T:
    x=d[d.t==t]; q=pd.qcut(x.f,5,labels=False); a=np.array([x.f[q==i].mean()-f0 for i in range(5)]); b=np.array([ff-mid(x[q==i]) for i in range(5)]); s=np.array([np.std([ff-mid(x[(q==i)&(x.h!=j)]) for j in range(20)])*19/np.sqrt(19) for i in range(5)]); w=1/s**2; am=(w*a).sum()/w.sum(); bm=(w*b).sum()/w.sum(); sl=(w*(a-am)*(b-bm)).sum()/(w*(a-am)**2).sum(); se=1/np.sqrt((w*(a-am)**2).sum()); A.append(sl);B.append(se)
    print('  ',t,' '.join('%5.2f/%5.2f'%z for z in zip(a,b)),'| feet lower for each foot of drop, inside the type: %.2f +- %.2f'%(sl,se))
A,B=np.array(A),np.array(B); w=1/B**2; print('   all types, inside the type: %.2f +- %.2f (1 = the drop is all of it, 0 = only the name)'%((w*A).sum()/w.sum(),1/np.sqrt(w.sum())))
