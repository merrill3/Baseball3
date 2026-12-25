# Brief item 3: what MLB's drift by type (507f) would do to our misses by height and type, by arithmetic on g7 (over the plate; ours/MLB, bands from under 1.2 to over 3.6 ft).   SCR=.. python3 missdrift.py
import sys; sys.argv=['x']; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from sim15c import *
from lib19 import ours,PIT; K=[901,902]
d=ours('g7',K); r=lambda e,w:np.concatenate([np.fromfile(f'{PIT}/g7-{s}.{e}','<f4').reshape(-1,w) for s in K]); s9=r('s9',18); s14=r('s14',5); rad=s9[:,11].astype(float); mu=s9[:,2].astype(float); sd=(s14[:,4]*s9[:,8]*s9[:,9]).astype(float); t=d.t.values; z=d.z.values
W=lambda m,s,R:np.where(R>0,1-(cdf((R-m)/s)-cdf((-R-m)/s)),1); b=np.clip(np.digitize(z,[1.2,1.6,2,2.5,2.9,3.2,3.6]),0,7); ov=d.px.abs().values<.83
m=pd.read_pickle(S+'/m/sw.pkl'); mb=np.digitize(m.plate_z,[1.2,1.6,2,2.5,2.9,3.2,3.6]); mt=m.t.map({k:i for i,k in enumerate(T)}).values; mo=(m.plate_x.abs()<.83).values
new=mu+(OURD-MLBD)[t]*np.clip(z-2.4,-1.5,1.5)-MID[t]
for lab,mm,scale in(('as it is',mu,None),("MLB's drift",new,None),("MLB's drift, reach refitted by type",new,'fit')):
    k=np.ones(8)
    if scale:
        for i in range(8):
            a=t==i; tgt=W(mu[a],sd[a],rad[a]).mean(); lo,hi=.5,2.
            for _ in range(25):
                q=(lo+hi)/2; lo,hi=(q,hi) if W(mm[a],sd[a]*q,rad[a]).mean()<tgt else (lo,q)
            k[i]=q
    w=W(mm,sd*k[t],rad); g=[]; n=[]; print(lab,'spread x',k.round(2) if scale else '')
    for i in range(8):
        a=[100*w[ov&(t==i)&(b==j)].mean() for j in range(8)]; q=[100*m.whiff.values[mo&(mt==i)&(mb==j)].mean() for j in range(8)]; N=[(mo&(mt==i)&(mb==j)).sum() for j in range(8)]; g+= [abs(x-y) for x,y in zip(a,q)]; n+=N; print('  ',T[i],' '.join('%5.1f/%4.1f'%(x,y) for x,y in zip(a,q)))
    print('   mean gap, points %.2f; all misses %.2f'%(np.average(g,weights=n),100*w.mean()))
