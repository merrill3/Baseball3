# The rule for direction, fitted on our own stored balls to MLB's whole spreads (nine 10-degree bins in each cell) and to the share of hard balls fouled past the lines.   SCR=.. python3 fit15.py ARM-SEED[,..]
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
KEY='c D I Z L E P N B'.split()
def model(d,q,cap=(45,45)):
    la=d.la0.values-14.85-3.35*d.path.values; u=np.minimum(1,np.abs(d.u.values)); return q['c']+q['D']*(d.depth.values-30)+q['I']*d.inn.values+q['Z']*(d.z.values-2.55)-q['L']*np.clip(la,-cap[0],cap[1])+q['E']*(d.ev.values-88)/10+q['P']*d.path.values-d.n15.values/d.noise.values*q['N']*(q['B']+(1-q['B'])*u)*d.own.values
def ready(names): O=ours(names,True); O['own']=O.noise/(23*(.78+.22*np.minimum(1,O.u.abs()))); return O
def resid(d,C,H,q,T,cap=(45,45),both=False):
    p=model(d,q,cap); fair=np.abs(p)<=45; h=hist(C,p,fair); f=fouls(H,(~fair).astype(float)); r=[]; 
    for a,b,n,(nm,_,_) in zip(h,T[0],T[1],C): w=(n>1500)[:,None]; r.append(((a-b)*w/(.012*(1 if nm!='type' else 1.6))/np.sqrt(len(n))).ravel())
    return np.concatenate(r+[2*(f-T[2])/.01/np.sqrt(13)])
START=dict(c=14,D=2.65,I=30,Z=3,L=.6,E=2.5,P=1.938,N=18,B=.6)
def solve(d,T,free,start,cap=(45,45)):
    C=cells(d); H=hard(d); sc=dict(c=5,D=1,I=10,Z=5,L=.3,E=2,P=2,N=8,B=.3); g=lambda x:dict(start,**{k:v*sc[k] for k,v in zip(free,x)})
    q=least_squares(lambda x:resid(d,C,H,g(x),T,cap),[start[k]/sc[k] for k in free],diff_step=.02,max_nfev=25); return g(q.x),2*q.cost
def tell(q,x): return ' '.join('%s %.3f'%(k,q[k]) for k in KEY)+'   misfit %.1f'%x
def job(a): n,free,start,cap,names=a; d=ready(names); T=target(); q,x=solve(d,T,free,start,cap); return n,q,x
if __name__=='__main__':
    names=sys.argv[1].split(','); d=ready(names); T=target(); C=cells(d); H=hard(d); p=d.pull.values; fair=np.abs(p)<=45; h=hist(C,p,fair); f=fouls(H,(~fair).astype(float)); r=[(((a-b)*(n>1500)[:,None]/(.012*(1 if nm!='type' else 1.6))/np.sqrt(len(n)))**2).sum() for a,b,n,(nm,_,_) in zip(h,T[0],T[1],C)]; print('as it is: misfit %.1f, by table %s, fouls %.1f'%(sum(r)+(4*(f-T[2])**2/1e-4/13).sum(),np.round(r,1),(4*(f-T[2])**2/1e-4/13).sum())); del d
    A=[k for k in KEY if k!='P']; J=[('all eight',A,START,(45,45),names),('no height',[k for k in A if k!='Z'],dict(START,Z=0),(45,45),names),('no exit speed',[k for k in A if k!='E'],dict(START,E=0),(45,45),names),('even spread',[k for k in A if k!='B'],dict(START,B=1),(45,45),names),('launch held to 30',A,START,(30,30),names),('launch -30 to 60',A,START,(30,60),names),('launch -60 to 45',A,START,(60,45),names),('launch only as spread',[k for k in A if k!='L'],dict(START,L=0),(45,45),names)]
    with Pool(4) as P: [print('%-22s'%n,tell(q,x),flush=True) for n,q,x in P.imap(job,J,chunksize=1)]
