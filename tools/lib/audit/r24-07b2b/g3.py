# 7b2b: a wider place off center and the cut together, told on the game's own balls.   python3 g3.py
from game import *
from scipy.optimize import minimize
S0=1.2768
def wider(d,f,shift=0.,s0=1.18):   # place() again with its spread x f: the ball keeps its quantile. Its middle: read back by type, height and place
    A=np.c_[pd.get_dummies(d.t.astype(int)).values.astype(float),d.z-2.4,d.end,d.front-30]; m=A@np.linalg.lstsq(A,d.x.values,rcond=None)[0]; m=m*1.12; P=N0.cdf; a,b=P((-2.7-m)/s0),P((2.7-m)/s0); u=np.clip((P((d.x.values-m)/s0)-a)/(b-a),0,1); m2,s=m+shift,s0*f; a,b=P((-2.7-m2)/s),P((2.7-m2)/s); return np.clip(m2+s*N0.ppf(np.clip(a+u*(b-a),1e-9,1-1e-9)),-2.69,2.69)
if __name__=='__main__':
    d=rows('/root/w/recc/c-201.f32','/root/w/recc/c-202.f32'); M=M26(); print('MLB            ',line5(M[0],M[1]),'+ %.1f no angle'%M[2]); print('spread now %.3f, x1.1 gives %.3f'%(d.x.std(),wider(d,1.1).std()))
    def go(f,sh,c): x=wider(d,f,sh); return told(d,c,x)
    def loss(v): a,b,k,_=go(v[0],v[1],(v[2],v[3],v[4])); return sum(cost(a,b,M)[:3])/3+4*max(0,abs(b.sum()-50.8)-.3)+20*max(0,1-v[0])
    R=[('base',1,0,(1.4315,3.908,0)),('paper rule',1,0,(1.16,4.645,.567)),('+ x1.1',1.1,0,(1.16,4.645,.567)),('+ x1.2',1.2,0,(1.16,4.645,.567)),('+ x1.3',1.3,0,(1.16,4.645,.567))]
    for n,fix in (('fit, no line',1),('fit, line .567',2)):
        g=lambda v,fix=fix:np.r_[v,0. if fix==1 else .567]; r=minimize(lambda v:loss(g(v)),[1.25,0.,1.5 if fix==1 else 1.0,4.5],method='Nelder-Mead',options=dict(maxfev=110,initial_simplex=np.array([1.25,0.,1.5 if fix==1 else 1.0,4.5])+np.array([[0,0,0,0],[.1,0,0,0],[0,.1,0,0],[0,0,.1,0],[0,0,0,-1.]]))); v=g(r.x); R.append((n+' '+str(np.round(v,3).tolist()),v[0],v[1],tuple(v[2:])))
    for n,f,sh,c in R: a,b,k,G=go(f,sh,c); print('%-14s'%n,line5(a,b),'glanced %.1f sd %.2f'%((1-k).mean()*100,G['x'].std())); show(a,b,M,'')
    print('fair M',f_(M[0])); print('fair r',f_(a)); print('foul M',f_(M[1])); print('foul r',f_(b))
