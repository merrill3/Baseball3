# 7b2q5, written after the controls failed: how well the plays could tell start from ask at best (the likelihood's own information at the planted truth, one MLB-sized set), and which knowledge would tell them apart.   python3 -I -W ignore info640.py > out/info640.txt
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib640 import *
H=pd.read_pickle('/root/w/H640.pkl'); H=H[H.f.notna()]
def info(x,t,known,perfect):
    x=x.copy(); 
    if perfect: x['f']=x.F
    e=np.unique(np.quantile(x.f,np.arange(.1,1,.1) if not perfect else np.arange(.02,1,.02))); c=np.unique(cells(x,e) if not perfect else np.digitize(x.f,e),return_inverse=True)[1]; n=np.bincount(c)
    P=lambda t:np.column_stack([np.bincount(c,weights=p) for p in probs(np.asarray(t,float),x).T])/n[:,None]
    fr=[k for k in range(8) if N[k] not in known]; p=np.clip(P(t),1e-6,1); J=[]
    for k in fr: h=np.zeros(8); h[k]=.01 if k not in (4,5) else .002; J.append((P(np.array(t)+h)-P(np.array(t)-h))/(2*h[k]))
    J=np.array(J); I=np.einsum('abc,dbc,bc->ad',J,J,n[:,None]/p); V=np.linalg.pinv(I,rcond=1e-12); i,j=fr.index(0) if 0 in fr else None,fr.index(1); s=V[i,i]**.5; a=V[j,j]**.5; return s,a,(V[i,i]+V[j,j]+2*V[i,j])**.5
print('best errors, seconds: start, ask, their sum; about %d plays a set'%4400)
for i,n,oc in ((2,'home',(4,5,6)),(1,'third',(2,))):
    x=H[(H.i==i)&H.occ.isin(oc)&(H.arm=='nearR')]
    for l,t in (('as planted, both (ask .32, his race .07, top .95)',(.293,.32,.1,.1,.07,.95,0,.3)),('ask .12',(.293,.12,.1,.1,.07,.95,0,.3)),('a wide race .30',(.293,.32,.3,.1,.30,.95,0,.3)),('wide race, ask 0',(.293,.0,.3,.1,.30,.95,0,.3))):
        print('%-6s %-50s '%(n,l)+' | '.join('%s %.3f %.3f %.3f'%((k,)+info(x,t,kn,pf)) for k,kn,pf in (('as built',(),0),('top known',('top',),0),('top and race known',('top','width'),0),('his dare known',('d','j'),0),('seconds known exactly',(),1))))
