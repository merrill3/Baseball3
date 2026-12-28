# 7b2r (549), Part 2.6: with two out he runs on contact; with fewer he may have to look first. The same balls (our clock from two-out start on both), MLB's and ours, by launch and by where it goes: how much later (or shyer) he is with fewer than two out, in seconds of our own clock. No full counts (with two out and a full count he runs with the pitch). python3 -W ignore start49.py
from same49 import *
import glob
b=pd.concat([pd.read_csv(f,usecols=['game_pk','at_bat_number','balls','strikes']) for f in glob.glob('/root/w/bip/*.csv')+glob.glob('/root/w21/bip/*.csv')]); b['ab']=b.game_pk*1000+b.at_bat_number; b=b.drop_duplicates('ab').set_index('ab')
d=same(); d=d.join(b[['balls','strikes']],on='ab'); full=(d.balls==3)&(d.strikes==2); d=d[~full]
# the clock as if every runner left on contact (.2 s): what the ball and his legs allow
S={1:18.,2:26.}
def runT(D,v,v0=5.,a=20.): q=(v*v-v0*v0)/(2*a); return np.where(D<=q,(np.sqrt(v0*v0+2*a*D)-v0)/a,(v-v0)/a+(D-q)/v)
s=d.frm.map(S).values; n=(d.to-d.frm).values; v=d.v.fillna(27.3).values; d['m0']=d.u_ball+.12-(.2+runT(90*n-s,v)+(n-1)*.12); d=d[d.reach]
def lgfit(X,t,w):
    b=np.zeros(X.shape[1])
    for _ in range(40):
        p=1/(1+np.exp(-np.clip(X@b,-30,30))); H=(X*(w*p*(1-p))[:,None]).T@X+1e-9*np.eye(X.shape[1]); s=np.linalg.solve(H,X.T@(w*(t-p))); b+=s
        if abs(s).max()<1e-9: break
    p=1/(1+np.exp(-np.clip(X@b,-30,30))); G=X*(w*(t-p))[:,None]; V=np.linalg.inv(H); return b,np.sqrt(np.diag(V@(G.T@G)@V))
if __name__=='__main__':
    L=[('grounder, under 0',d.la<0),('0 to 10',d.la.between(0,10)),('10 to 20',d.la.between(10,20)),('20 to 30',d.la.between(20,30)),('30 up',d.la>30)]
    for k in ('s13','s2h','d1h'):
        print('\n== %s: tried of 100 at none, one, two out: MLB | ours on the same balls | a second of our clock is worth (logit), and what fewer than two out costs MLB, none and one (seconds, error)'%KN[k]); q=d[d.kind==k]
        for n,m in [('all',d.la>-99)]+L+[('left (direction < -5)',d.p<-5),('middle and right',d.p>=-5),('grounder left',(d.la<5)&(d.p<-5)),('grounder right',(d.la<5)&(d.p>5)),('no man behind him (first empty)',d.occ&1==0),('first taken',(d.occ&1==1))]:
            x=q[m[q.index]]
            if x.w.sum()<250: continue
            X=np.c_[np.ones(len(x)),x.m0.clip(-2,2.5),x.outs==0,x.outs==1].astype(float); b,e=lgfit(X,x.tried.values,x.w.values); f=lambda c:' '.join('%3.0f'%(100*wav(x[x.outs==o][c],x[x.outs==o].w)) for o in range(3)); print('  %-32s %s | %s | %.2f | %5.2f (%.2f) %5.2f (%.2f) | %d'%(n,f('tried'),f('ugo'),b[1],b[2]/b[1],e[2]/b[1],b[3]/b[1],e[3]/b[1],x.w.sum()))
