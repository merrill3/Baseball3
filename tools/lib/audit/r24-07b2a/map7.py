# 7b2a: the bat gives a bell (its middle on a line in the bat's direction and the turn), and a curved map M takes it to the field: M gathers balls toward the two sides and spreads them over the middle, so its slant comes by itself.
# Fitted on 2024-25, read on 2026, one part after another.   python3 map7.py [--curve=0|1]
from fit7 import *
soft=lambda x,w:w*J.logaddexp(0,x/w); G=np.array([-45,-36,-27,-18,-9,0,9,18,27,36,45.])
P0=dict(A=15.5,bat=1.3,kt=.65,ku=.65,c=7.7, s0=2.2,kk=.5,uu=.6, w=-9.,wt=0.,wk=0.,m2=-5.,s2=3.3, side=0.,sidet=0., hin=0.,hint=0., z=0.,mix=0., kf=0.,rl=0.,ra=0.,**{'l%d'%i:0. for i in range(10)},**{'g%d'%i:0. for i in range(10)},**{'h%d'%i:0. for i in range(10)})
PART=dict(sizes='A bat kt c s0 kk uu',topped='ku',map=' '.join('g%d'%i for i in range(10)),air=' '.join('h%d'%i for i in range(10)),stray='w wt wk m2 s2',field='rl ra',side='side sidet',cross='hin hint',height='z mix',soft='kf',lefty=' '.join('l%d'%i for i in range(10)))
def knots(x,left=0):  # the map told backward: where on the field (G) lies what the bat aimed at; its slope between knots e^g on the ground, e^h more in the air
    r=J.exp(J.array([x['g%d'%i]+left*x['l%d'%i] for i in range(10)]))*9; a=J.exp(J.array([x['g%d'%i]+x['h%d'%i]+left*x['l%d'%i] for i in range(10)]))*9; Y=lambda r:J.concatenate([J.zeros(1),J.cumsum(r)]); y0,y1=Y(r),Y(a); y0=y0-y0[5]; y1=y1-y1[5]; return y0,y1
def law(x,d):
    u=J.clip(d['u'],-70,70); top=J.clip(-u,0,40)/20
    mu=x['A']-x['kt']*u-(x['ku']-x['kt'])*soft(u,3.)+x['bat']*d['ad']+x['c']*d['ins']+x['side']*d['L']+x['sidet']*d['L']*top+x['hin']*d['hin']+x['hint']*d['hin']*top+x['z']*d['z']+x['mix']*top*d['ad']/20
    s=J.exp(x['s0']+J.abs(x['kk'])*d['kept']+x['uu']*(u/40)**2/(1+(u/40)**2)); w=jax.nn.sigmoid(x['w']+x['wt']*top+x['wk']*d['kept']); return mu,s,w
def back(x,d,p):
    a=jax.nn.sigmoid((d['la']-10)/2); p=J.clip(p-(d['L']-.5)*(x['rl']*(1-a)+x['ra']*a),-60,60); j=J.clip(((p+45)//9).astype(int),0,9); P=[]
    for left in (0,1):
        y0,y1=knots(x,left); sl=lambda y:(y[1:]-y[:-1])/9; f=lambda y:(y[j]+(p-J.array(G)[j])*sl(y)[j],sl(y)[j]); (p0,r0),(p1,r1)=f(y0),f(y1); P.append(((1-a)*p0+a*p1,(1-a)*r0+a*r1))
    return tuple(J.where(d['L']>0,l,r) for r,l in zip(*P))
front=lambda x,k,d:jax.nn.sigmoid(J.interp(d['u'],J.array(KN),k)-x['kf']*(d['kept']-.2)*5)   # a softer ball glances away more often
def both(x,k,d):
    mu,s,w=law(x,d); K=front(x,k,d); y,r=back(x,d,d['p']); lo,_=back(x,d,0*mu-45.); hi,_=back(x,d,0*mu+44.999); s2=J.exp(x['s2']); f=(1-w)*norm.pdf(y,mu,s)*r+w*norm.pdf(d['p'],x['m2'],s2); In=(1-w)*(norm.cdf((hi-mu)/s)-norm.cdf((lo-mu)/s))+w*(norm.cdf((45-x['m2'])/s2)-norm.cdf((-45-x['m2'])/s2)); return K,f,In
def nll(x,k,d): K,f,In=both(x,k,d); return -J.mean(J.where(d['fair']>0,J.log(K*f+1e-9),J.log(1-K*In+1e-9)))
def cells(x,k,d):
    mu,s,w=law(x,d); K=front(x,k,d); s2=J.exp(x['s2']); e=np.r_[-45,E8[1:-1],44.999]; c=[(1-w)*norm.cdf((back(x,d,0*mu+q)[0]-mu)/s)+w*norm.cdf((q-x['m2'])/s2) for q in e]; return J.stack([b-a for a,b in zip(c,c[1:])],1)*K[:,None]
import fit7; fit7.P0=P0; fit7.nll=nll; fit7.cells=cells; fit7.law=law
def ladder(L,tr,te,D,E,verbose=1,X=None,K=None,on=()):
    on=list(on); out={}
    for p in L:
        on+=PART[p].split()
        if p=='topped' and X: X=dict(X,ku=X['kt'])
        if p=='stray': X=dict(X,w=-3.)
        free=[n for n in on if not(n=='ku' and 'topped' not in L)]; X,K,l=fit(D,free,X,K)
        if 'topped' not in L[:L.index(p)+1]: X['ku']=X['kt']
        out[p]=(X,np.asarray(K).tolist()); read(X,K,te,E,'+ %s (%.4f)'%(p,l),verbose and p==L[-1])
    return X,K,out
if __name__=='__main__':
    tr,te=m[m.y<2026],m[m.y==2026]; D,E=data(tr),data(te); L=[a for a in sys.argv[1:] if a[:2]!='--'] or 'sizes topped map air soft stray side cross height lefty'.split(); 
    if '--once' in sys.argv:
        on=sum([PART[p].split() for p in L],[]); X=dict(P0); X.update(w=-3.) if 'stray' in L else 0; X,K,l=fit(D,on,X); X.update({} if 'topped' in L else {'ku':X['kt']}); read(X,K,te,E,' '.join(L)[:0]+(sys.argv[-1][2:] if sys.argv[-1]!='--once' else 'all')+' (%.4f)'%l); out={'all':(X,np.asarray(K).tolist())}; json.dump(out,open('/root/w/once-%s.json'%sys.argv[-1][2:],'w')); sys.exit()
    X,K,out=ladder(L,tr,te,D,E)
    if '--drop' in sys.argv: sys.exit()
    print({n:round(v,3) for n,v in X.items()}); y0,y1=knots(X); print('field      ',G.astype(int).tolist()); print('bat, ground',np.asarray(y0).round(1).tolist()); print('bat, air   ',np.asarray(y1).round(1).tolist()); print('front',np.asarray(jax.nn.sigmoid(J.array(K))).round(2).tolist()); json.dump(out,open('/root/w/map7.json','w'))
