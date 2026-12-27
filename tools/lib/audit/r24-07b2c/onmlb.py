# 7b2c, part 1.3: the rule asked of MLB's own swings, none of our balls in it. A ball's place off center is read back from how far it left the closing line; what it keeps of a square hit's speed is told from
# MLB's balls met square (within 10 degrees of the line), times the rule. Fitted on 2024-25, read on 2026.   python3 onmlb.py
from share import *; from scipy.optimize import minimize
A,B_=add(swings((2024,2025))),add(swings((2026,))); BB=[-90,-65,-55,-45,-35,-25,-15,15,25,35,45,55,65,90]; QS=[.05,.2,.4,.6,.8,.95]; OPT=os.environ.get('COL','today'); COL=dict(today=G0,mend=dict(G0,whole=1,grip=.35,fric=9.))[OPT]
def ready(m):   # each ball's place off center, by its own swing: the collision read backward
    X=np.linspace(-2.695,2.695,181); a=lambda c:m[c].values[:,None]; vb=.915*a('release_speed'); ln=closing(vb,a('bat_speed'),a('fall'),a('aa')); L,E=collide(np.arcsin(X/2.7)[None]+ln,vb,a('bat_speed'),a('fall'),a('aa'),a('spin'),COL); _,e0=collide(ln,vb,a('bat_speed'),a('fall'),a('aa'),a('spin'),COL)
    i=np.abs(L-a('la')).argmin(1); j=np.arange(len(m)); m['x']=X[i]; m['L']=np.maximum(0,1-E[j,i]/e0[:,0]); m['b']=np.digitize(m.la-m.line,BB)-1; return m
A,B_=[ready(q.sample(90000,random_state=1).copy()) for q in (A,B_)]
def told(m,p,r,one=False):   # off, lose, slip over, slip under, power, shape
    o,l,so,su,pw,gk=p; so=su if one else so; sq=m.s.values[np.abs(m.la-m.line)<10]; n=len(m); u=r.random(n); X=np.abs(m.x.values); return np.interp(r.random(n),(np.arange(len(sq))+.5)/len(sq),np.sort(sq))*(1-np.minimum(.95,o*m.L.values**l))*np.exp(-np.where(m.x<0,so,su)*X**pw*GQ(gk,u))
def tab(m,s): return np.array([[*np.quantile(s[(m.b==i).values],QS)] for i in range(len(BB)-1)])
def loss(p,m,T_,one,fx=lambda p:p):
    p=fx(np.asarray(p))
    if min(p[0],p[1],p[4],p[5])<=.05 or p[2]<0 or p[3]<0: return 9e3
    return (((tab(m,told(m,p,np.random.default_rng(3),one))-T_)/.012)**2).sum()
if __name__=='__main__':
    TA,TB_=tab(A,A.s.values),tab(B_,B_.s.values); print('collision:',OPT,'| MLB 2026 against 2024-25: %.0f'%(((TA-TB_)/.012)**2).sum())
    R={'today\'s topped-only loss':None,'one rule, no slip':([.5,.7],lambda p:np.r_[p,0,0,2,2]),'one rule, slip the same on both':([.35,.6,.05,1.7],lambda p:np.r_[p[0],p[1],p[2],p[2],p[3],2]),'slip apart, shape 1':([.35,.6,.1,.03,1.7],lambda p:np.r_[p,1]),'slip apart, shape 2':([.35,.6,.1,.03,1.7],lambda p:np.r_[p,2]),'slip apart, shape free':([.35,.6,.1,.03,1.7,2],lambda p:p)}
    for n,v in R.items():
        if v is None: f=lambda m:np.interp(np.random.default_rng(3).random(len(m)),(np.arange((np.abs(m.la-m.line)<10).sum())+.5)/(np.abs(m.la-m.line)<10).sum(),np.sort(m.s.values[np.abs(m.la-m.line)<10]))*(1-.798*m.L.values**.7465)*np.where(m.x<0,1-np.minimum(.3415,.1222*np.abs(m.x.values)**2.595),1); g=[tab(m,f(m)) for m in (A,B_)]; print('%-34s misfit %.0f, on 2026 %.0f'%(n,(((g[0]-TA)/.012)**2).sum(),(((g[1]-TB_)/.012)**2).sum())); continue
        x0,fx=v; r=minimize(lambda p:loss(p,A,TA,False,fx),x0,method='Nelder-Mead',options=dict(maxfev=220,initial_simplex=np.r_[[x0],np.array(x0)*(1+.25*np.eye(len(x0)))])); p=fx(r.x); print('%-34s misfit %.0f, on 2026 %.0f | off %.3f lose %.3f slip over %.3f under %.3f power %.2f shape %.2f'%(n,r.fun,loss(p,B_,TB_,False),*p),flush=True)
        if n=='slip apart, shape 2': best=p
    G=tab(A,told(A,best,np.random.default_rng(3))); print('off the line: MLB 5 20 40 60 80 95 % | the rule (shape 2)'); [print('%4d to %3d %s | %s'%(BB[i],BB[i+1],' '.join('%.2f'%v for v in TA[i]),' '.join('%.2f'%v for v in G[i]))) for i in range(len(TA))]
