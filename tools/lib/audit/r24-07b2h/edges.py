# 7b2h: what the new flight does outside its own 10 to 40 degrees (low balls to their first bounce, pop-ups), and how sure the shape's rows are for a side.   python3 edges.py NAME
from lib7h import *; from told import load
q=dict(Q0,**json.load(open('/root/w/fit/%s.json'%sys.argv[1]))); d=load((104,105)); d=d[(d.foul==0)]
for a,b in ((-20,-5),(-5,0),(0,5),(5,10),(10,14),(40,50),(50,60),(60,75)):
    k=d[(d.la>=a)&(d.la<b)]; Z=k[['spinZ','cutZ','dragZ','airZ']].values; o,n=(fly(k.ev,k.la,k.pull,k.aa,x,Z) for x in (Q0,q)); D=n-o; print('launch %3d to %3d: carry %s ft, time %s s (10th 50th 90th of the change) | carry was %.0f'%(a,b,T3(np.nanquantile(D[:,R_],[.1,.5,.9]),1),T3(np.nanquantile(D[:,T_],[.1,.5,.9]),3,7),np.nanmedian(o[:,R_])))
d=mlb((2024,2025)); r=np.random.default_rng(2); G=d.game_pk.unique()
for j in range(3):
    o=[]
    for R in (None,True,False):
        x=d[(d.ev>=EB[j])&(d.ev<EB[j+1])&((d.R==R) if R is not None else True)]; v=[]
        for _ in range(5): m=x.game_pk.isin(r.permutation(G)[:len(G)//2]); a,b=table(x[m]),table(x[~m]); N=np.minimum(a[:,:,4],b[:,:,4]); v.append([off(shape(a[:,:,c]),shape(b[:,:,c]),N,30)[0]/2 for c in (3,1)])
        o.append('%.1f/%.1f'%tuple(np.mean(v,0)))
    print('floor of the shape (mean/middle) %d up: all, right, left'%EB[j],o)
