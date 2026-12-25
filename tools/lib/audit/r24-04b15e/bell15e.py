# One bell for every type: which spread, blur and edge give Savant's steps for all balls hit? Middles free by type.   SCR=.. python3 bell15e.py
from ruler15e import *; SH=np.array([(lambda h:h/h.sum())(z(2,t)+z(4,t)) for t in T]); W=np.array([(z(2,t)+z(4,t)).sum() for t in T]); W=W/W.sum()
def model(m,s,sg,ed,tail=0): g=np.linspace(-ed,ed,541); w=norm.pdf(g,m,s); w=w/w.sum(); e=np.arange(-4.5,5); return np.diff(norm.cdf((e[:,None]-g)/max(sg,.02))@w)
def allm(s,sg,ed): r=[min((minimize(lambda v:((model(v[0],s,sg,ed)-SH[i])**2).sum()*1e4,[a],method='Nelder-Mead',options=dict(xatol=.01)) for a in(SH[i]@K,)),key=lambda r:r.fun) for i in range(8)]; return np.array([model(q.x[0],s,sg,ed) for q in r]),[q.x[0] for q in r]
def j(a): h,m=allm(*a); return a,h,m
if __name__=='__main__':
    with Pool(4) as P: Q=P.map(j,[(s,sg,ed) for s in(1.5,1.7,1.9,2.2,2.6) for sg in(0,.2,.3,.4,.5,.6) for ed in(2.6,2.7,2.8,2.9)],chunksize=4)
    f=lambda h:(W*np.sqrt(((h-SH)**2).mean(1))).sum()*100; Q.sort(key=lambda q:f(q[1])); print('best (spread, blur, edge): misfit, points; steps of all types less MLB\'s, -3 to 3')
    for sg in(0,.2,.3,.4,.5,.6):
        for ed in(2.7,2.8,2.9):
            a,h,m=next(q for q in Q if q[0][1]==sg and q[0][2]==ed); print(a,'%.2f |'%f(h),' '.join('%+.1f'%x for x in 100*(W@(h-SH))[1:8]),'| FF',' '.join('%+.1f'%x for x in 100*(h-SH)[0][1:8]),'| middles',np.round(m,2))
