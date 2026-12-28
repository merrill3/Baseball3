# 7b2q parts 1, 2, 4: the reader of time in hand. Learned on our own plays (seconds to spare at each base, and the relay's over the batter) from what MLB's file has too: who has it, where (Savant's cells), speed off the bat, launch, bat side, the men's sprint speeds. A quadratic a fielder; read on plays it wasn't learned on.
from lib623 import *
T=['m1','m2','m3','m4','two2','two3','two4']; NEED=dict(m1=0,m2=0,two2=0,m3=2,two3=2,m4=6,two4=6)
MIN={'m1':0}
def feat(d,p):
    r=np.hypot(d.wx,d.wy)/50-2; a=np.arctan2(d.wx,d.wy)*2; e=(d.ev.clip(40,110)-85)/15; l=(d.la.clip(-60,10)+15)/20; F=[r,a,e,l]; 
    X=[np.ones(len(d))]+F+[F[i]*F[j] for i in range(4) for j in range(i,4)]+[r**3,a**3,r*r*a,r*a*a,(e<-1)*(e+1),d.b,d.b*r,d.b*a]+[(d[v].fillna(27.)-27)/2 for v in ('vb','v1','v2','v3')]
    for bx,by in ((63.6,63.6),(0,127.3),(-63.6,63.6),(0,0)): q=np.hypot(d.wx-bx,d.wy-by); X+=[q/50,np.minimum(q,25)/25]
    return np.nan_to_num(np.column_stack([np.asarray(x,float) for x in X]))
def learn(d):
    M={}
    for p in range(1,7):
        x=d[d.pos==p]
        if len(x)<200: continue
        F=feat(x,p)
        for t in T:
            y=x[t].values; k=np.isfinite(y); 
            if k.sum()<150: continue
            A=F[k]; b=np.linalg.solve(A.T@A+.5*np.eye(A.shape[1]),A.T@y[k]); M[p,t]=(b,np.std(y[k]-A@b))
    return M
def read(d,M):
    d=d.copy()
    for t in T:
        d['h_'+t]=np.nan
        for p in range(1,7):
            if (p,t) in M: i=(d.pos==p).values; d.loc[i,'h_'+t]=feat(d[i],p)@M[p,t][0]
        bit=NEED[t]; d.loc[(d.occ.astype(int)&bit)!=bit,'h_'+t]=np.nan
    return d
def logit(X,y,ridge=1e-3):
    X=np.column_stack([np.ones(len(X)),X]); b=np.zeros(X.shape[1])
    for _ in range(40): p=1/(1+np.exp(-np.clip(X@b,-30,30))); W=p*(1-p)+1e-9; H=(X*W[:,None]).T@X+ridge*np.eye(len(b)); s=np.linalg.solve(H,X.T@(y-p)-ridge*b); b+=s; 
    p=1/(1+np.exp(-np.clip(X@b,-30,30))); return b,np.sqrt(np.diag(np.linalg.inv(H))),(y*np.log(p+1e-12)+(1-y)*np.log(1-p+1e-12)).sum()
def pair():   # ours read by a reader learned on the other two seasons
    H=pd.concat([ours(a,[591,592,593,594]).assign(arm=a) for a in ('h8','hb15')],ignore_index=True); H['fold']=(H.seed%2); A=learn(H[H.fold==0]),learn(H[H.fold==1]); H=pd.concat([read(H[H.fold==0],A[1]),read(H[H.fold==1],A[0])],ignore_index=True); return H,read(mlb(),learn(H))
