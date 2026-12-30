# 7b2u14: 676's emulator and reader with this folder's arms first, and the rows this step adds: ordinary tries at release, feet to go by the pitcher's hand, pitchers' lasting feet at release. One code for the emulator (weights) and the seasons (weights of 1).
import sys,os,json; H8=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H8+'/../r24-07b2u13',H8]
import emu676 as E6; from emu676 import *; H8=os.path.dirname(os.path.abspath(__file__)); _l5=lev5
def lev8(n): f='%s/arms/l%s.json'%(H8,n); return dict(dict(adapt=.8,hold=0.,lead=[12.,18.],path=90.,at=1.),**json.load(open(f))) if os.path.exists(f) else _l5(n)
for m in (E6,rows671,rows671.E0,lib673,read671,sys.modules['lib676']): m.lev=m.lev5=lev8
lev5=lev8; PQ=[5,10,25,50,75,90,95]; MREL=[-3.9,-3.1,-1.7,-.1,1.6,3.4,4.4]; MHAND=dict(right=56.48,left=55.89)
def wq(x,w,q): i=np.argsort(x); return np.interp(np.array(q)/100,(np.cumsum(w[i])-.5*w[i])/w.sum(),x[i])
def hrows(T2,d,left,p,w):       # w: tries. Ordinary: under 6 ft past MLB's own mean at release, as MLB's list was cut
    T2,d,left,w=[np.asarray(x,float) for x in (T2,d,left,w)]; o=T2-OM['mean']<6; m=lambda x,q:(w[q]*x[q]).sum()/w[q].sum(); mu=m(T2,o); r=dict(relsd=(m((T2-mu)**2,o))**.5); r.update({'rel %d'%q:v for q,v in zip(PQ,wq(T2[o],w[o],PQ)-mu)})
    R,L=[m(d,o&(left==h)) for h in (0,1)]; r.update(dR=R,dL=L,dhand=L-R,relhand=m(T2,o&(left==1))-m(T2,o&(left==0)),holdT2=E0.lasting(p,T2,w)); return r
