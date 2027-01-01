# 7b2f52: MLB's written depth beside the tracked one on the same balls; hits each man HAD of 1,000 low balls; third's 135 ft by who meets it.   python3 -I -W ignore more.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib52 import *
m=prep(M(),1); D={a:prep(O(a),0) for a in ('off','t16f')}; F=open(OUT+'more.txt','w')
def both(*a): print(*a); print(*a,file=F)
for p,n in MEN[:4]: q=m[(m.man==p)&m.trk&~m.hit]; w=np.hypot(q.x,q.z); q=q[w.notna()]; w=w[w.notna()]; both(n,'outs: written feet 10 50 90',pct(w,f='%.0f'),'| tracked',pct(q.r,f='%.0f'),'| written less tracked, middle by year',' '.join('%.0f'%np.median((w-q.r)[q.y==y]) for y in Y),'| correlation %.2f'%w.corr(q.r),'| second under 15: written %.1f tracked %.1f of 100'%(100*(np.hypot(q.x,q.z-B2)<15).mean(),100*(q.d2<15).mean()))
al=lambda d:np.ones(len(d),bool); S=[('MLB',m,np.ones(len(m)))]+[x for a in D for x in ((a,D[a],np.ones(len(D[a]))),(a+' bat',D[a],rew1(m,D[a])[0]))]
t=lambda r:fr((10*r[0],10*r[1],[10*x for x in r[2]]))
for lab,f in (('hits he had, of 1,000 low balls',lambda d,p:(d.man==p)&d.hit),('balls he had, of 1,000 low balls',lambda d,p:d.man==p)):
    for p,n in MEN: r=[share(d,w,f(d,p).values,al(d)) for _,d,w in S]; both(lab,n,'| MLB',t(r[0]),'|',' | '.join('%s %s%s'%(S[i][0],t(r[i]),star(r[i],r[0])) for i in range(1,5)))
