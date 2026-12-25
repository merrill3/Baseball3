# The rule for direction, fitted on our own stored balls to MLB's whole spreads (nine 10-degree bins in each cell) and to the share of hard balls fouled past the lines.   SCR=.. python3 fit15.py ARM-SEED[,..]
#   W: how much less depth and place count under 10 degrees, at 40 degrees under (1: not at all). M: a mishit slides off, more for a ball met far off centre (0: off). K: depth held to 30 -K..K inches
#   pull = c + D x (depth - 30) + I x feet in + Z x (height - 2.55) - L x (launch above the bat's own path, held to -LO..HI) + E x (exit speed - 88)/10 + P x Swing Path + the ball's own draw x N x (B + (1 - B) x how far off centre)
from lib15 import *; from ours15 import ours; from scipy.optimize import least_squares; from multiprocessing import Pool
G=np.arange(-45,46,10.)
def cells(d):   # list of (name, cell index) for whole-spread cells
    k=np.digitize(d.la,[10,25,50])-0; o=[('launch',np.digitize(d.la,[a for a,_ in LB][1:]),11)]
    for n,c,B in (('exit speed',d.ev,EB),('place',d.inn.clip(-1.59,1.59),IB),('pitch speed',d.v.clip(70.1,103),VB)): o.append((n,k*len(B)+np.digitize(c,[a for a,_ in B][1:]),4*len(B)))
    o.append(('type',np.digitize(d.la,[10,25,50])*8+d.t.map({t:i for i,t in enumerate('FF SI FC SL ST CU CH FS'.split())}).fillna(-99).values.astype(int),32)); return o
def hard(d): h=((d.ev>=90)&(d.la>=-10)&(d.la<35)).values; return h,np.digitize(d.inn,[a for a,_ in IB][1:]),np.digitize(d.la,[5,15,25]),np.digitize(d.ev,[95,100,105])
def hist(d,p,w):   # shares in the nine bins, by cell
    b=np.clip(((p+45)/10).astype(int),0,8); o=[]
    for n,c,m in cells(d) if isinstance(d,pd.DataFrame) else d: ok=(c>=0)&w; H=np.bincount(c[ok]*9+b[ok],minlength=9*m).reshape(m,9).astype(float); o.append(H/np.maximum(1,H.sum(1,keepdims=True)))
    return o
def fouls(H,fo): h,i,l,e=H; return np.concatenate([np.bincount(x[h],fo[h],minlength=m)/np.maximum(1,np.bincount(x[h],minlength=m)) for x,m in ((i,5),(l,4),(e,4))])
def target(ys=(2024,2025,2026)):
    M=mlb(ys,False); M=M[M.la.notna()&M.ev.notna()&((M.foul==1)|(M.inplay==1))]; M['fo']=(M.foul==1).astype(float); F=fouls(hard(M),M.fo.values); f=M[(M.inplay==1)&(M.pull.abs()<=48)]; C=cells(f); N=[np.bincount(c[c>=0],minlength=m) for _,c,m in C]; return hist(C,f.pull.clip(-44.9,44.9).values,np.ones(len(f),bool)),N,F
KEY='c D I Z L E P N B W M K'.split()
def model(d,q,cap=(45,45)):
    la=d.la0.values-14.85-3.35*d.path.values; u=np.minimum(1,np.abs(d.u.values)); w=1-q['W']*np.clip((10-d.la.values)/40,0,1); return q['c']+w*(q['D']*np.clip(d.depth.values-30,-q['K'],q['K'])+q['I']*d.inn.values)+q['Z']*(d.z.values-2.55)-q['M']*np.maximum(0,(75-d.ev.values)/10)-q['L']*np.clip(la,-cap[0],cap[1])+q['E']*(d.ev.values-88)/10+q['P']*d.path.values-d.n15.values/d.noise.values*q['N']*(q['B']+(1-q['B'])*u)*d.own.values
def ready(names): O=ours(names,True); O['own']=O.noise/(23*(.78+.22*np.minimum(1,O.u.abs()))); return O
def resid(d,C,H,q,T,cap=(45,45),both=False):
    p=model(d,q,cap); fair=np.abs(p)<=45; h=hist(C,p,fair); f=fouls(H,(~fair).astype(float)); r=[]; 
    for a,b,n,(nm,_,_) in zip(h,T[0],T[1],C): w=np.sqrt(np.minimum(n,3*n.mean())/n.sum())[:,None]*(.6 if nm=='type' else 1); r.append(((a-b)*w/.01).ravel())
    return np.concatenate(r+[1.5*(f-T[2]*1.05)/.01/np.sqrt(13)])
START=dict(c=14,D=2.65,I=30,Z=3,L=.6,E=2.5,P=1.938,N=20,B=.6,W=0,M=0,K=99)
def solve(d,T,free,start,cap=(45,45)):
    C=cells(d); H=hard(d); sc=dict(c=5,D=1,I=10,Z=5,L=.3,E=2,P=2,N=8,B=.3,W=.5,M=3,K=10); g=lambda x:dict(start,**{k:v*sc[k] for k,v in zip(free,x)})
    q=least_squares(lambda x:resid(d,C,H,g(x),T,cap),[start[k]/sc[k] for k in free],diff_step=.01,x_scale='jac',max_nfev=40); return g(q.x),2*q.cost
def tell(q,x): return ' '.join('%s %.3f'%(k,q[k]) for k in KEY)+'   misfit %.1f'%x
def job(a): n,free,start,cap,names=a; d=ready(names); T=target(); q,x=solve(d,T,free,start,cap); return n,q,x
if __name__=='__main__':
    names=sys.argv[1].split(','); A='c D I Z L E N B'.split(); c=(45,45); Q=lambda **k:dict(START,**k)
    J=[('eight',A,START,c,names),('no Z',[k for k in A if k!='Z'],Q(Z=0),c,names),('no E',[k for k in A if k!='E'],Q(E=0),c,names),('B 1',[k for k in A if k!='B'],Q(B=1),c,names),('+W',A+['W'],Q(W=.3),c,names),('+M',A+['M'],Q(M=2),c,names),('+K',A+['K'],Q(K=14),c,names),('+W K',A+['W','K'],Q(W=.3,K=14),c,names),('+W K M',A+['W','K','M'],Q(W=.3,K=14,M=2),c,names),('+W K M, cap 60',A+['W','K','M'],Q(W=.3,K=14,M=2),(60,60),names),('W K M, no Z',[k for k in A if k!='Z']+['W','K','M'],Q(W=.3,K=14,M=2,Z=0),c,names),('W K, no Z',[k for k in A if k!='Z']+['W','K'],Q(W=.3,K=14,Z=0),c,names)]
    with Pool(4) as P: [print('%-22s'%n,tell(q,x),flush=True) for n,q,x in P.imap(job,J,chunksize=1)]
