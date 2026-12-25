# The arithmetic's two tables for a new flight, from tosses in place of played seasons: what a direction off the bat comes to (SCR/fo/m/bend.pkl, bend15e.py's shape) and what a ball is worth (SCR/fo/m/hits.pkl).
#   SCR=.. python3 tables.py balls ARM SEED,SEED N PARTS   writes SCR/tb0 .. from played swings;   then toss them (toss04jb.js);   python3 tables.py read BALLS=TOSS.bip ..  (hits from the toss in the parks)
import sys,os,numpy as np,pandas as pd; S=os.environ['SCR']
if sys.argv[1]=='balls':
    w=np.concatenate([np.fromfile(f'{S}/pit/{sys.argv[2]}-{s}.s15','<f4').reshape(-1,20) for s in sys.argv[3].split(',')]); w=w[(abs(w[:,19])<72)&np.isfinite(w[:,11])&(w[:,12]>20)&(abs(w[:,11])<89)]; w=w[np.random.default_rng(1).permutation(len(w))[:int(sys.argv[4])]]; p=-w[:,19]; L=w[:,4]
    for i,k in enumerate(np.array_split(np.arange(len(w)),int(sys.argv[5]))): np.column_stack([w[k,12].round(1),w[k,11].round(1),np.where(L[k]>0,p[k],-p[k]).round(1),L[k]]).astype('<f4').tofile(f'{S}/tb{i}'); (w[k,11]-w[k,10]).astype('<f4').tofile(f'{S}/tb{i}.aa')
    sys.exit()
E_=np.array([-90,-60,-52,-48,-45,-42,-38,-32,-24,-16,-8,0,8,16,24,32,38,42,45,48,52,60,90.]); LA=[-91,-20,0,10,18,25,32,40,50,65,91]; mid=(E_[1:]+E_[:-1])/2; d=[]; H=[]
for a in sys.argv[2:]:
    f,t=a.split('='); x=np.fromfile(f,'<f4').reshape(-1,4); b=np.fromfile(t,'<f4').reshape(-1,23); ok=(b[:,0]==0)&(abs(b[:,4])<45); d.append(pd.DataFrame(dict(la=x[:,1],ev=x[:,0],out=np.where(x[:,3]>0,x[:,2],-x[:,2]),end=np.where(ok,b[:,4],np.nan)))); H.append(b[ok,1:18])
d=pd.concat(d); d['fair']=d.end.notna(); M=[]
for a,b in zip(LA,LA[1:]):
    x=d[(d.la>=a)&(d.la<b)]; i=np.digitize(x.out,E_)-1; g=np.array([x.fair.values[i==j].mean() if (i==j).sum()>8 else (0. if abs(mid[j])>45 else 1.) for j in range(len(mid))]); y=x[x.fair&(x.out.abs()<60)]; D=(y.end-y.out).clip(-25,25); B=np.polyfit(y.out,D,3); M.append(dict(a=a,b=b,B=B,mid=mid,g=g)); print('%4d %3d n %6d |'%(a,b,len(x)),' '.join('%5.1f'%(v+np.polyval(B,v)) for v in(-40,-20,0,20,40)),'| left over %.1f'%(D-np.polyval(B,y.out)).std())
pd.to_pickle(M,S+'/fo/m/bend.pkl'); b=np.concatenate(H); from importlib import util
ix=lambda ev,la,p:(np.clip((ev-50)//4,0,17).astype(int)*37+np.clip((la+20)//3,0,36).astype(int))*21+np.clip((p+52.5)//5,0,20).astype(int)
c=b[:,5].astype(int)-7; k=ix(b[:,0],b[:,1],b[:,3]); N=np.bincount(k,minlength=60000).astype(float); r=[np.bincount(k,m,60000) for m in(c==4,c==2,(c>=1)&(c<4))]
# thin cells borrow from the cells beside them (exit speed, launch, direction): 6 balls' worth
A=N.reshape(-1); sh=lambda v:v[:18*37*21].reshape(18,37,21)
from scipy.ndimage import gaussian_filter as G
n=sh(N); sm=[np.divide(G(sh(q),.8),np.maximum(G(n,.8),1e-6)) for q in r]; R=[]
for q,s in zip(r,sm): v=np.zeros(60000); v[:18*37*21]=(sh(q)+6*s).ravel(); R.append(v)
N2=np.zeros(60000); N2[:18*37*21]=(n+6).ravel(); pd.to_pickle((N2,R),S+'/fo/m/hits.pkl'); print(len(b),'fair balls in the table')
