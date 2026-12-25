# The rule taken into the game: one slope and one curve for the turn, the same over and under the ball: centre = A - g u - q u|u|/1000 + (B0 + B1 u) x bat direction + inn x feet inside; spread (s0 + s2 u^2/1000)(1 + kk (share of speed lost)^2).   SCR=.. python3 odd15d.py OUT.json
import sys; from shape15d import *
def fit2(z):
    n,F,D=z; v=dict(V0); x=np.array([{'g':.45,'q':7.}.get(c,v.get(c)) for c in F],float); st=[{'g':.08,'q':3.}.get(c,ST.get(c)) for c in F]
    def full(x): w={**v,**dict(zip(F,x))}; g,q=w.pop('g'),w.pop('q',0.); w.update(gl=-g,gh=-g,gq=q,hq=-q,sh=w['sl']); return w
    for r in range(4): x=minimize(lambda x:nll(full(x),D),x,method='Nelder-Mead',options=dict(maxiter=300,initial_simplex=np.vstack([x]+[x+np.eye(len(F))[i]*st[i]*(1 if r==0 else .4) for i in range(len(F))]))).x
    return n,F,full(x),nll(full(x),D),x
if __name__=='__main__':
    d=pd.read_pickle(S+'/m/dirk.pkl'); d=d[(d.k>.3)&np.isfinite(d.k)]; r=np.random.default_rng(3).permutation(len(d)); D=U.arr(d.iloc[r[:40000]]); D2=U.arr(d.iloc[r[40000:80000]]); h=d.iloc[r[300000:]]; Z=U.arr(h); b=['A','g','q','B0','B1','s0','sl','kk','inn']; E=[-90,-60,-45,-35,-25,-15,-5,5,15,25,35,45,60]; f=Z[6]; I=[(Z[1]>=a)&(Z[1]<c)&Z[7] for a,c in zip(E,E[1:])]; print('MLB       ',' '.join('%.2f'%f[i].mean() for i in I))
    with Pool(3) as P: R=P.map(fit2,[('odd',b,D),('odd, again',b,D2),('odd less B1',[c for c in b if c!='B1'],D)],chunksize=1)
    for n,F,v,c,x in R: k=keep(v,Z); print('%-11s'%n,' '.join('%.2f'%k[i].mean() for i in I),'| misfit %.0f'%c,' '.join('%s %.4g'%z for z in zip(F,x)))
    json.dump(R[0][2],open(sys.argv[1],'w'))
