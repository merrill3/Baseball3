# 4b10d part 1: MLB's timing by strikes on the same types and places: the bat's direction where it meets or passes the ball (degrees, lower earlier), whole curves.   part1.py RULED
import sys; from swings import *
def wq(x,w,q): i=np.argsort(x); c=np.cumsum(w[i]); return np.interp(np.array(q)*c[-1],c,x[i])
Q=[.05,.1,.25,.5,.75,.9,.95]
def line(d,w,m):
    x,v=d.ad.values[m],w[m]; q=wq(x,v,Q); mu=np.average(x,weights=v); return ' '.join('%6.1f'%k for k in q)+' | mean %6.1f sd %.1f'%(mu,np.sqrt(np.average((x-mu)**2,weights=v)))
D=load(sys.argv[1]); D=D[(D.bs>50)&D.ad.notna()].reset_index(drop=True); D.to_pickle('/root/w/mlbsw.pkl'); s,g,c,y=D.s.values,D.g.values,D.b.values*3+D.s.values,D.y.values
print(len(D),'MLB swings with bat tracking'); print('direction at the ball, quantiles',Q)
for i in range(3):
    m0=g==i; w=np.zeros(len(D)); w[m0]=weights(D[m0],s[m0],s[m0]==2); L=[]
    for j in range(3): m=m0&(s==j)&(w>0); print(GN[i],j,line(D,w,m)); L.append(m)
    for n,r in (('contact',~D.miss.values),('misses',D.miss.values)): print('   %s: mean, sd by strikes '%n,' | '.join('%.1f, %.1f'%(a,np.sqrt(np.average((D.ad.values[k]-a)**2,weights=w[k]))) for m in L for k in [m&r] for a in [np.average(D.ad.values[k],weights=w[k])]))
    print('   by year, mean 1 less 0, 2 less 0 strikes:',' '.join('%d %+.1f %+.1f'%(Y,*[np.average(D.ad.values[L[j]&(y==Y)],weights=w[L[j]&(y==Y)])-np.average(D.ad.values[L[0]&(y==Y)],weights=w[L[0]&(y==Y)]) for j in (1,2)]) for Y in (2024,2025,2026)))
    # by count: ahead and behind, against 0-0, same places
    k=np.where(m0)[0]; d=D.iloc[k]; W=weights(d,c[k],c[k]==0); print('   by count, mean less 0-0 (sd), misses %:',' '.join('%d-%d %+.1f (%.1f) %.0f;'%(q//3,q%3,np.average(d.ad[c[k]==q],weights=W[c[k]==q])-d.ad[c[k]==0].mean(),np.sqrt(np.cov(d.ad[c[k]==q],aweights=W[c[k]==q])),100*np.average(d.miss[c[k]==q],weights=W[c[k]==q])) for q in range(12)))
    # by speed
    vb=[0,92,95,97,110] if i==0 else ([0,79,83,86,110] if i==1 else [0,83,86,89,110]); print('   by speed, mean at 0/1/2 strikes:',' | '.join('%g+ %s'%(a,' '.join('%.1f'%np.average(D.ad.values[m],weights=w[m]) for j in range(3) for m in [L[j]&(D.v.values>=a)&(D.v.values<b)])) for a,b in zip(vb,vb[1:])))
    # misses by the bat's direction, by strikes: does the timing alone carry the change?
    e=np.array([-90,-40,-30,-20,-10,0,10,20,30,90]); b=np.clip(np.digitize(D.ad.values,e)-1,0,8); R=np.array([[np.average(D.miss.values[m],weights=w[m]) if m.sum()>50 else np.nan for q in range(9) for m in [L[j]&(b==q)]] for j in range(3)]); H=np.array([np.bincount(b[m],w[m],9)/w[m].sum() for m in L]); print('   share of swings by direction (-40 -30 -20 -10 0 10 20 30)'); [print('      ',j,' '.join('%5.1f'%(100*v) for v in H[j]),' missed %:',' '.join('%5.1f'%(100*v) for v in R[j])) for j in range(3)]
    M=lambda a,b:100*np.nansum(H[a]*R[b]); print('   misses %.1f / %.1f / %.1f; with no strikes\' misses by direction and two\'s timing %.1f, the other way %.1f'%(M(0,0),M(1,1),M(2,2),M(2,0),M(0,2)))
