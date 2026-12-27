# 7b2b: g3.py's search with the fouls' speeds in it, and a cut for each side.   python3 g4.py VARIANT
from g3 import *
EV=np.array([0,60,70,75,80,85,90,95,130.]); LB=[-91,-25,-10,10,25,50,70,91]
m=pd.read_pickle('/root/w/m.pkl'); m=m[(~m.fair)&m.la.notna()&m.ev.notna()]; J0=np.histogram2d(m.la,m.ev,[LB,EV])[0]; J0/=J0.sum()/100; TW=float(os.environ.get('TW',0))
d=rows('/root/w/recc/c-201.f32','/root/w/recc/c-202.f32',n=40000); M=M26()
def play(v): # f, shift, cut under, power, cut over, power, line under, line over
    x=wider(d,v[0],v[1]); G=geo(d,x); a=np.abs(x+.0317); cu=np.where(x>0,v[2]*np.exp(v[6]*(G['line']-.7)),v[4]*np.exp(v[7]*(G['line']-.7))); k=np.where(G['back'],0.,1/(1+(a/cu)**np.where(x>0,v[3],v[5]))); n=len(d)/100; H=lambda l,w:np.histogram(l,E,weights=w)[0]/n; F=k*G['C']; L=k*(1-G['C']); j=np.histogram2d(np.r_[G['la'],G['g']],np.r_[G['e'],G['ev']],[LB,EV],weights=np.r_[L,1-k])[0]; j/=j.sum()/100; return H(G['la'],F),H(G['la'],L)+H(G['g'],1-k),50*np.abs(j/100-J0/100).sum(),(1-k).mean()*100,j
tv=lambda a:50*np.abs(np.r_[a[0]+a[1]*0,a[1:]]/a.sum()-M[0]/M[0].sum()).sum()
def loss(v,b_=0):
    if v[0]<.95 or min(v[2:6])<.6: return 99
    a,b,s,_,_=play(v); return sum(cost(a,b,M)[:3])/3+.5*s+TW*tv(a)+4*max(0,abs(b.sum()-50.8)-.3)
V={'one':([1.1,.05,1.5,3.],lambda q:np.r_[q[:4],q[2:4],0,0]),'line':([1.1,.05,1.5,3.,.4],lambda q:np.r_[q[:4],q[2:4],q[4],q[4]]),'cuts':([1.1,.05,1.5,3.,1.6,3.],lambda q:np.r_[q,0,0]),'sharp':([1.2,.05,1.5],lambda q:np.r_[q,4.5,q[2],4.5,0,0]),'both':([1.2,.15,1.54,2.9,1.57,2.6,.3,0.],lambda q:q),'width1':([.05,1.5,3.],lambda q:np.r_[1,q,q[1:],0,0])}
print('base  ',end=''); a,b,s,g,j=play([1,0,1.4315,3.908,1.4315,3.908,0,0]); print(line5(a,b),'glanced %.1f, fouls\' launch and speed wrong %.1f, fair launch wrong %.1f'%(g,s,tv(a)))
for n in sys.argv[1:]:
    x0,f=V[n]; x0=np.array(x0); st=dict(width1=np.array([.1,.1,-.6]),both=np.array([.1,.1,.1,-.5,.15,-.5,.3,.3])).get(n,np.array([.1,.1,.1,-.6,.15,.6][:len(x0)])); r=minimize(lambda q:loss(f(q)),x0,method='Nelder-Mead',options=dict(maxfev=130,initial_simplex=np.r_[[x0],x0+np.diag(st)])); v=f(r.x); a,b,s,g,j=play(v); print(n,np.round(v,3).tolist()); print('      ',line5(a,b),'glanced %.1f, fouls\' launch and speed wrong %.1f | fair launch wrong %.1f | loss %.2f'%(g,s,tv(a),r.fun)); show(a,b,M,'')
N=M26((2026,)); show(a,b,N,'read on 2026'); print('fair launch wrong on 2026: %.1f'%(50*np.abs(a/a.sum()-N[0]/N[0].sum()).sum()))
if len(sys.argv)==2:
    print('fair M',f_(M[0])); print('fair r',f_(a)); print('foul M',f_(M[1])); print('foul r',f_(b))
    for i in range(7): print(LB[i],'MLB ',f_(J0[i]),'| rule',f_(j[i]))
