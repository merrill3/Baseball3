# fit15.py made smooth: each ball's own random draw is summed over instead of drawn, so the fit settles.   SCR=.. python3 fits15.py ARM-SEED[,..]     Prints each rule's numbers, its misfit, and the misfit by table.
from fit15 import *; from scipy.special import ndtr; import time
KEY.extend('SCVA'); START.update(S=0,C=45,V=0,Z=0,A=0)
def mean(d,q,cap):
    la=d['la0']-14.85-3.35*d['path']; w=1-q['W']*np.clip((10-la-14.85)/40,0,1); return q['c']+w*(q['D']*np.clip(d['depth']-30,-q['K'],q['K'])+q['I']*d['inn'])+q['Z']*(d['z']-2.55)-q['L']*np.clip(la,-cap[0],cap[1])+q['E']*(d['ev']-88)/10+q['P']*d['path']-q['M']*np.maximum(0,(75-d['ev'])/10)-q['S']*np.clip(d['lift'],-q['C'],q['C'])*np.where(d['lift']<0,1+q['A'],1)+q['V']*(d['v']-90), q['N']*(q['B']+(1-q['B'])*np.minimum(1,np.abs(d['u'])))*d['own']
def prep(d): C=cells(d); H=hard(d); return {k:d[k].values.astype(float) for k in 'la0 path depth inn z ev u own lift v'.split()},C,H
EW=float(os.environ.get('EW','0')); EVT=np.array([90.6,89.1,87.8,87.3,85.6,87.3,85.9,86.6]); REF=None; RW=float(os.environ.get('RW','2'))
def shr(c,w,m): ok=c>=0; h=np.bincount(c[ok],w[ok],minlength=m); return h/w.sum()
def parts2(P,q,T,cap=(45,45)):
    d,C,H=P; mu,s=mean(d,q,cap); F=ndtr((G[:,None]-mu)/s); B=np.diff(F,axis=0); r=[]
    for (nm,c,m),t,n in zip(C,T[0],T[1]):
        ok=c>=0; h=np.array([np.bincount(c[ok],B[k][ok],minlength=m) for k in range(9)]).T; h/=np.maximum(1e-9,h.sum(1,keepdims=True)); w=np.sqrt(np.minimum(n,3*n.mean())/n.sum())[:,None]*(.6 if nm=='type' else 1); r.append(((h-t)*w/.01).ravel())
    f=fouls(H,1-(F[-1]-F[0])); fa=F[-1]-F[0]
    if REF is not None: r.append(np.concatenate([RW*(shr(c,fa,m)-t)/.01 for (nm,c,m),t in zip(C[:2],REF)]))
    if EW: tc=C[4][1]%8; mt=np.bincount(tc,fa*d['ev'],8)/np.bincount(tc,fa,8); r.append(EW*(mt-EVT)*np.sqrt(np.bincount(tc,fa,8)/fa.sum()*8))
    r.append(1.5*(f-T[2]*1.05)/.01/np.sqrt(13)); return r
SC=dict(c=5,D=1,I=10,Z=5,L=.3,E=2,P=2,A=.3,N=8,B=.3,W=.5,M=3,K=10,S=.3,C=15,V=.5)
def solve2(P,T,free,start,cap=(45,45),n=60):
    g=lambda x:dict(start,**{k:v*SC[k] for k,v in zip(free,x)}); q=least_squares(lambda x:np.concatenate(parts2(P,g(x),T,cap)),[start[k]/SC[k] for k in free],diff_step=1e-4,max_nfev=n); q=g(q.x); r=parts2(P,q,T,cap); return q,[float((x**2).sum()) for x in r]
def job2(a): n,free,start,cap=a; q,x=solve2(PP,TT,free,start,cap); return n,q,x
def init(names,k): global PP,TT,REF; TT=target(); O=ready(names).iloc[::k]; PP=prep(O); f=(np.abs(O.pull.values)<=45).astype(float); REF=[shr(c,f,m) for _,c,m in PP[1][:2]] if os.environ.get('SHARE','1')=='1' else None; REF=[n/n.sum() for n in TT[1][:2]] if os.environ.get('SHARE')=='mlb' else REF
def show2(n,q,x): print('%-20s'%n,' '.join('%s %.2f'%(k,q[k]) for k in KEY if not(k in 'WMZELSVA' and q[k]==0) and not(k=='C' and q['S']==0) and not(k=='K' and q[k]>90)),'  misfit %.0f |'%sum(x),' '.join('%.0f'%v for v in x),flush=True)
if __name__=='__main__':
    names=sys.argv[1].split(','); A='c D I Z L E N B'.split(); c=(45,45); Q=lambda **k:dict(START,**k); no=lambda A,*z:[k for k in A if k not in z]; W=A+['W']; K=W+['K']
    J=[('eight',A,Q(),c),('no Z',no(A,'Z'),Q(Z=0),c),('no E',no(A,'E'),Q(E=0),c),('B 1',no(A,'B'),Q(B=1),c),('+W',W,Q(W=.3),c),('+M',A+['M'],Q(M=2),c),('+K',A+['K'],Q(K=14),c),('+W K',K,Q(W=.3,K=14),c),('+W K, no Z',no(K,'Z'),Q(W=.3,K=14,Z=0),c),('+W K, no E',no(K,'E'),Q(W=.3,K=14,E=0),c),('+W K, B 1',no(K,'B'),Q(W=.3,K=14,B=1),c),('+W K M',K+['M'],Q(W=.3,K=14,M=2),c),('+W, cap 60',W,Q(W=.3),(60,60)),('+W, cap 30',W,Q(W=.3),(30,30)),('+W, no Z',no(W,'Z'),Q(W=.3,Z=0),c),('+W, no Z E',no(W,'Z','E'),Q(W=.3,Z=0,E=0),c)]
    with Pool(4,init,(names,3)) as P: print('misfit by table: launch, exit speed, place, pitch speed, type, hard fouls'); [show2(*r) for r in P.imap(job2,J,chunksize=1)]
    init(names,3); d,C,H=PP; O=ready(names).iloc[::3]; p=O.pull.values; fair=np.abs(p)<=45; h=hist(C,p,fair); f=fouls(H,(~fair).astype(float)); r=[(((a-b)*np.sqrt(np.minimum(n,3*n.mean())/n.sum())[:,None]*(.6 if nm=='type' else 1)/.01)**2).sum() for a,b,n,(nm,_,_) in zip(h,TT[0],TT[1],C)]+[((1.5*(f-TT[2]*1.05)/.01)**2/13).sum()]; print('n11 as it is: misfit %.0f |'%sum(r),np.round(r))
