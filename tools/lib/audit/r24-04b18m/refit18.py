# The eight numbers of direction refitted so that the ball is FIELDED where MLB's are, with the curve between bat and field (state.md 507). 4b15m's smooth fit, its bins carried back to the bat through the flight.
#   SCR=.. python3 refit18.py ARM-SEED[,..] FLIGHT.json FREE_LETTERS 'W=.7,...' [FREE 'HELD' ..]     FLIGHT.json: slice18.py's names (w, at, tilt, sdrag ..)
import os,sys,json; H0=__file__.rsplit('/',2)[0]; sys.path[:0]=[H0+'/r24-04b15m',H0+'/r24-04b18m']; import fits15 as F; from fits15 import *; import slice18 as SL; from scipy.interpolate import RegularGridInterpolator as RGI
def heading(ev,la,s,q):   # where a ball is fielded: a ball in the air where it lands, a low one as it passes 120 ft
    R,A=SL.fly(ev,la,s,q); e=1.; R2,A2=SL.fly(ev,la,s,dict(q,cut=1)) if 0 else (R,A); return R,A
EG=np.arange(20,121,10.); LG=np.array([-90,-10,0,5,10,14,18,22,26,30,35,40,50,60,75,90.]); SG=np.arange(-100,101,4.)
def edges(q):
    if 'W' in q: import spin18 as SP; SL.fly=lambda ev,la,s,q: SP.fly1(ev,la,s,4+.3*la,np.zeros(len(ev)),q)   # the spin from the contact: the bat's path at its mean for that launch
    e,l,s=np.meshgrid(EG,LG,SG,indexing='ij'); f=(l>-10)&(l<76); A=s.copy(); R,a=SL.fly(e[f],np.minimum(75,l[f]),s[f],q); lo=(l[f]<10); w=np.where(lo&(R<120),R/120*.5+.5*0+(1-R/120)*1.,.5); A[f]=np.where(lo&(R<120),s[f]+(a-s[f])*(2-R/120),a)   # after the first bounce it keeps its last heading: twice the angle so far, seen from home
    A=np.maximum.accumulate(A,axis=2)+1e-6*np.arange(len(SG)); I=np.empty(e.shape[:2]+(10,))
    for i in range(len(EG)):
        for j in range(len(LG)): I[i,j]=np.interp(G,A[i,j],SG)
    return RGI((EG,LG),I),RGI((EG,LG,SG),A)
def parts3(P,q,T,cap=(45,45)):
    d,C,H=P; mu,s=mean(d,q,cap); Fk=ndtr((P_E-mu)/s); B=np.diff(Fk,axis=0); r=[]
    for (nm,c,m),t,n in zip(C,T[0],T[1]):
        ok=c>=0; h=np.array([np.bincount(c[ok],B[k][ok],minlength=m) for k in range(9)]).T; h/=np.maximum(1e-9,h.sum(1,keepdims=True)); w=np.sqrt(np.minimum(n,3*n.mean())/n.sum())[:,None]*(.6 if nm=='type' else 1); r.append(((h-t)*w/.01).ravel())
    fa=Fk[-1]-Fk[0]; r.append(1.5*(fouls(H,1-fa)-T[2]*1.05)/.01/np.sqrt(13))
    if F.REF is not None: r.append(np.concatenate([F.RW*(shr(c,fa,m)-t)/.01 for (nm,c,m),t in zip(C[:2],F.REF)]))
    return r
def start(names,k,q):
    global P_E,MAP; F.init(names,k); F.parts2=parts3; I,MAP=edges(q); d=F.PP[0]; P_E=I(np.c_[d['ev'].clip(20,120),d['la0'].clip(-90,90)]).T
if __name__=='__main__':
    names=sys.argv[1].split(','); fl=json.load(open(sys.argv[2])) if sys.argv[2]!='none' else {}; q=dict(SL.B,**fl); a=sys.argv[3:]; J=[(f'{x} | {y}',list(x),dict(START,**{k:float(v) for k,v in (z.split('=') for z in y.split(',') if z)}),(45,45)) for x,y in zip(a[::2],a[1::2])]
    with Pool(4,start,(names,int(os.environ.get('STEP','4')),q)) as P:
        for n,qq,x in P.imap(F.job2,J,chunksize=1): F.show2(n[:20],qq,x)
