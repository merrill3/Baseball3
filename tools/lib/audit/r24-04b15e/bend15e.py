# 4b15d's bendmap.py with caught fouls counted foul: SCR is a folder beside fo with its own bend.pkl (state.md 511). How our balls bend between the bat and where they are fielded, and which stay fair, by launch and direction as they leave (an arm's .s15 beside its .bip). Writes SCR/m/bend.pkl.   SCR=.. python3 bendmap.py ARM SEED,SEED
import sys,os,numpy as np,pandas as pd; S=os.environ['SCR']; A,K=sys.argv[1],[int(s) for s in sys.argv[2].split(',')]; L=[-91,-20,0,10,18,25,32,40,50,65,91]; E=np.array([-90,-60,-52,-48,-45,-42,-38,-32,-24,-16,-8,0,8,16,24,32,38,42,45,48,52,60,90.])
r=[]
for s in K:
    b=np.fromfile(f'{S}/pit/{A}-{s}.bip','<f4').reshape(-1,17); w=np.fromfile(f'{S}/pit/{A}-{s}.s15','<f4').reshape(-1,20); ev=np.round(np.maximum(20,w[:,12]),1); la=np.round(np.clip(w[:,11],-80,89),1); f=np.full(len(w),np.nan); i=0; miss=0
    for j in range(len(b)):
        q=i
        while q<min(i+400,len(w)) and not(abs(ev[q]-b[j,0])<.06 and abs(la[q]-b[j,1])<.06): q+=1
        if q<min(i+400,len(w)): f[q]=b[j,3] if abs(b[j,3])<45 else np.nan; i=q+1
        else: miss+=1
    print(A,s,'balls in play',len(b),'not matched',miss); r.append(pd.DataFrame(dict(la=la,ev=ev,out=-w[:,19],end=f)))
d=pd.concat(r); d['fair']=d.end.notna(); mid=(E[1:]+E[:-1])/2; M=[]; print('launch | degrees left at, that half stay fair (other side, pull side) | where a ball left at -40 -20 0 20 40 is fielded')
for a,b in zip(L,L[1:]):
    x=d[(d.la>=a)&(d.la<b)]; i=np.digitize(x.out,E)-1; g=np.array([x.fair.values[i==j].mean() if (i==j).sum()>8 else (0. if abs(mid[j])>45 else 1.) for j in range(len(mid))]); y=x[x.fair&(x.out.abs()<60)]; D=(y.end-y.out).clip(-25,25); B=np.polyfit(y.out,D,3,w=np.ones(len(y))); fine=np.arange(-70,70.1,.5); pf=np.interp(fine,mid,g); n=fine<0; lo=fine[n][np.argmin(abs(pf[n]-.5))]; hi=fine[~n][np.argmin(abs(pf[~n]-.5))]; M.append(dict(a=a,b=b,B=B,lo=lo,hi=hi,mid=mid,g=g)); print('%4d %3d n %6d | %5.1f %5.1f |'%(a,b,len(x),lo,hi),' '.join('%5.1f'%(v+np.polyval(B,v)) for v in(-40,-20,0,20,40)),'| left over %.1f'%(D-np.polyval(B,y.out)).std())
pd.to_pickle(M,S+'/m/bend.pkl')
