# 7b2b: g4.py's fit with place() itself told again (rec.sh EXACT=1).   python3 g5.py NAME [starts..]
from game import *; from scipy.optimize import minimize
EV=np.array([0,60,70,75,80,85,90,95,130.]); LB=[-91,-25,-10,10,25,50,70,91]
m_=pd.read_pickle('/root/w/m.pkl'); m_=m_[(~m_.fair)&m_.la.notna()&m_.ev.notna()&(m_.y<2026)]; J0=np.histogram2d(m_.la,m_.ev,[LB,EV])[0]; J0/=J0.sum()/100; LT=np.arange(-70,81,10.); HH=lambda l,w=None:np.histogram(np.clip(l,-69.99,79.99),LT,weights=w)[0]
def Mla(y): z=pd.read_pickle('/root/w/m.pkl'); z=z[z.fair&z.la.notna()&z.y.isin(y)]; h=HH(z.la); return h/h.sum()
ML,ML6=Mla([2024,2025]),Mla([2026]); d=rows('/root/w/recx/c-201.f32','/root/w/recx/c-202.f32',n=int(os.environ.get('N',50000))); M=M26(); P=N0.cdf; m0,s0,q0,k0=d.hin.values,d.spot.values,d.kept.values,d.end.values
def place(f,sh,from_=1.):
    m=m0-sh; s=s0*f; a,b=P((-2.7-m)/s),P((2.7-m)/s); v=m+s*N0.ppf(np.clip(a+q0*(b-a),1e-9,1-1e-9)); t=np.clip((np.abs(v)-from_)/(2.7-from_),0,1); return -np.where(np.abs(v)>from_,np.sign(v)*(from_+(2.7-from_)*k0*t/(1+(k0-1)*t)),v).clip(-2.698,2.698)
def play(v):
    x=place(v[0],v[1]); G=geo(d,x); k=np.where(G['back'],0.,1/(1+(np.abs(x+.0317)/np.where(x>0,v[2],v[4]))**np.where(x>0,v[3],v[5]))); n=len(d)/100; H=lambda l,w:np.histogram(l,E,weights=w)[0]/n; F=k*G['C']; L=k*(1-G['C']); j=np.histogram2d(np.r_[G['la'],G['g']],np.r_[G['e'],G['ev']],[LB,EV],weights=np.r_[L,1-k])[0]; j/=j.sum()/100; h=HH(G['la'],F); return H(G['la'],F),H(G['la'],L)+H(G['g'],1-k),50*np.abs(j/100-J0/100).sum(),50*np.abs(h/h.sum()-ML).sum(),50*np.abs(h/h.sum()-ML6).sum()
def loss(v,W=(.5,3)):
    if v[0]<.9 or min(v[2:])<.6: return 99
    a,b,s,t,_=play(v); return sum(cost(a,b,M)[:3])/3+W[0]*s+W[1]*t+4*max(0,abs(b.sum()-FO)-.2)+BA*np.abs(five(a)-five(M[0])).sum()
five=lambda v:np.array([v[:4].sum()+v[4]*.5,v[4]*.5+v[5:7].sum(),v[7:9].sum()+v[9]*.5,v[9]*.5+v[10:12].sum(),v[12:].sum()]); BA=float(os.environ.get('BA',3)); FO=float(os.environ.get('FO',50.8))
def tell(t,v): a,b,s,h,h6=play(v); N=M26((2026,)); print('%-10s %s | %s | fouls\' launch and speed wrong %.1f | fair launch wrong %.1f, 2026 %.1f | as foulcut %.1f, left out %.1f (2026 %.1f, %.1f)'%(t,np.round(v,3).tolist(),line5(a,b),s,h,h6,*cost(a,b,M)[:2],*cost(a,b,N)[:2]),flush=True)
if __name__=='__main__':
    tell('base',[1,0,1.4315,3.908]*1+[1.4315,3.908]); tell('d',[1.137,.129,1.508,2.732,1.508,2.732])
    for n,x0,f in (('one',[1.15,.1,1.5,3.],lambda q:np.r_[q,q[2:]]),('no shift',[1.15,1.5,3.],lambda q:np.r_[q[0],0,q[1:],q[1:]]),('cuts',[1.15,.1,1.5,3.,1.5,2.7],lambda q:q)):
        if n not in sys.argv[1:]: continue
        x0=np.array(x0); st=np.diag([.12 if i==0 else .1 if v<2 else -.6 for i,v in enumerate(x0)]); r=minimize(lambda q:loss(f(q)),x0,method='Nelder-Mead',options=dict(maxfev=110,initial_simplex=np.r_[[x0],x0+st])); tell(n,f(r.x)); a,b,*_=play(f(r.x)); 
