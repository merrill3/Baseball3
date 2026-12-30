# 7b2f27, 1c and part 2: seconds at second, and our legs.   python3 -I -W ignore part2.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib27 import *
m,o=sets(); al=o; o=o[(o.inf==1)&(o.tb2>0)].copy(); w,x=go(o); print('worked again at 0, actual: went and out at second of 100, by man: '+' | '.join('%s %.1f %.1f, %.1f %.1f'%(nm[p],100*w[o.end==p].mean(),100*x[o.end==p].mean(),100*o.chose[o.end==p].mean(),100*o.out2[o.end==p].mean()) for p in (3,4,5,6,1,2)))
def solve(z,t,k,N=None):   # N: all balls he ended with, liners caught too, as MLB's are
    N=N or len(z); c=(z.out2.sum()-go(z)[1].sum())/N; f=lambda d:go(z,**{k:d})[1].sum()/N+c-t   # c: what wild throws and scoring take, held
    try: return brentq(f,-1.5,2.5)
    except ValueError: return np.nan
print('\nseconds for MLB\'s outs at second: A the ball later (MLB years) error; B the bar higher; then out of 100 gone: MLB (error), ours, A, B')
for ps,n in [((p,),nm[p]) for p in (3,4,5,6,1,2)]+[(P4,'the four')]:
    for (l,h),t in (((0,200),'all'),((0,90),'under 90'))+tuple(zip(EV,en)):
        a=m[m.end.isin(ps)&(m.ev>=l)&(m.ev<h)]; b=o[o.end.isin(ps)&(o.ev>=l)&(o.ev<h)]; full=al[al.end.isin(ps)&(al.ev>=l)&(al.ev<h)]; N=len(full)
        if len(a)<100 or len(b)<100: continue
        T=pc(a,lambda d:d.out2); U=pc(full,lambda d:d.out2); d=solve(b,T[0]/100,'d',N); q=solve(b,T[0]/100,'bar',N); ys=[solve(b,v/100,'d',N) for v in T[2]]; e=np.hypot(T[1],U[1])/100; er=abs(solve(b,T[0]/100-e,'d',N)-solve(b,T[0]/100+e,'d',N))/2; g=pc(won(a),lambda d:d.out2); r=lambda z:100*z[1].sum()/z[0].sum()
        print('  %-9s%-9s A %+.3f (%s) %.3f; B %+.3f; %.1f (%.1f), %.1f, %.1f, %.1f'%(n,t,d,' '.join('%+.2f'%v for v in ys),er,q,g[0],g[1],r(go(b)),r(go(b,d=d)),r(go(b,bar=q))))
print('\nour legs, 10 50 90, balls under 90 mph then all')
for lim in (90,200):
    for p in (3,4,5,6,1,2):
        z=o[(o.end==p)&(o.ev<lim)]; c=z[z.car2==0]; print('  %-8s n %d stop %s; stop to throw %s; feet %s; flight %s; man at the bag %s; ball there %s; runner there %s; margin %s; waits for the man %.0f, carries it %.0f of 100'%(nm[p],len(z),pct(z.T0_),pct(c.rdy-c.T0_),pct(z.td2,f='%.0f'),pct(c.fl),pct(z.cv),pct(z.tb2),pct(z.run),pct(z.mar),100*(c.cv>c.rdy+c.fl+1e-3).mean(),100*z.car2.mean()))
z=o[o.end.between(3,6)]; n=z[z.going==0]; print('runner: off with the pitch %.1f of 100; else feet off at contact %s; starts %s; sprint %s; seconds from contact %s'%(100*z.going.mean(),pct(n.s0,f='%.1f'),pct(n.go),pct(z.spd,f='%.1f'),pct(n.run)))
a=m[m.end.between(3,6)]; q=a[a.r1.notna()]; print('MLB runner on first: sprint %s, mean %.2f (%s) for ours %.2f; known %.0f of 100; left-handed pitcher %.0f of 100'%(pct(q.r1,f='%.1f'),q.r1.mean(),' '.join('%.2f'%q.r1[q.y==y].mean() for y in Y),z.spd.mean(),100*len(q)/len(a),100*a.lhp.mean()))
print('going, by man: out at second of 100: off with the pitch %.1f, not %.1f; without them A for the four under 90: %+.3f'%(100*z.out2[z.going==1].mean(),100*z.out2[z.going==0].mean(),solve(n[n.ev<90],m[m.end.between(3,6)&(m.ev<90)].out2.mean(),'d',int((al.end.between(3,6)&(al.ev<90)&(al.going==0)).sum()))))
print('\n(after rows were seen) nobody out of 100 balls the four ended with, 90 mph up, by men on: MLB (years) | ours (seasons)')
A,B=mlb27(),ours27(mlb27())
for t,q in (('empty',lambda d:d.bases==0),('first only, under two out',lambda d:(d.bases==1)&(d.outs<2)),('first only, two out',lambda d:(d.bases==1)&(d.outs==2))):
    f=lambda d:d[q(d)&d.end.between(3,6)&(d.ev>=90)]; h=lambda d:d.hit|d.err; x,y=pc(f(A),h),pc(f(B),h); z=f(B); print('  %-26s %.1f (%s) %.1f | %.1f (%s) %.1f; ours with a misplay %.0f of 100'%(t,x[0],f1(x[2]),x[1],y[0],f1(y[2]),y[1],100*(z.lost>0).mean()))
z=o[o.end.between(3,6)&(o.ev<90)]; l=z.lost>0; print('ours under 90: went with a misplay %.0f, without %.0f of 100; misplays %.0f of 100; bar .12, balls by margin at second (under -.3, -.3, 0, .12, .3, .6, 1 up): '%(100*z.chose[l].mean(),100*z.chose[~l].mean(),100*l.mean())+f1(100*np.histogram(z.mar,[-99,-.3,0,.12,.3,.6,1,99])[0]/len(z)))
print('\n(after rows were seen) a judging error added: s seconds of noise in what he sees, with C the bar b or D the ball d later (bar .12), set on went and out of 100 gone under 90; held out: went and out at second 90 up, and under 75 less 75 to 90')
def noisy(z,s,b=.12,d=0.): a=z.mar.values-d; g=norm.cdf((a-b)/s); return g,g/(1+np.exp(-np.clip(a/.07,-30,30)))
for p in P4+(P4,):
    ps=p if isinstance(p,tuple) else (p,); k=lambda D,l,h:D[D.end.isin(ps)&(D.ev>=l)&(D.ev<h)]; a,b=k(m,0,90),k(o,0,90); N=len(k(al,0,90)); G=a.went.mean()*N; V=a.out2.mean()*N; out=[]
    for n,f in (('C',lambda x:noisy(b,abs(x[0])+1e-3,x[1])),('D',lambda x:noisy(b,abs(x[0])+1e-3,.12,x[1]))):
        q=least_squares(lambda x:[(f(x)[0].sum()-G)/N*100,(f(x)[1].sum()-V)/N*100],[.2,.2],diff_step=.01); h=lambda l,u:(lambda z,M:[100*v.sum()/M for v in (noisy(z,abs(q.x[0])+1e-3,q.x[1]) if n=='C' else noisy(z,abs(q.x[0])+1e-3,.12,q.x[1]))])(k(o,l,u),len(k(al,l,u))); out.append('%s s %.2f, %.2f, miss %.2f; under 75 %s, 75 to 90 %s, 90 up %s'%(n,abs(q.x[0]),q.x[1],np.abs(q.fun).max(),f1(h(0,75)),f1(h(75,90)),f1(h(90,200))))
    M=lambda l,u:f1([100*k(m,l,u).went.mean(),100*k(m,l,u).out2.mean()]); print('  %-8s MLB under 75 %s, 75 to 90 %s, 90 up %s | '%('the four' if len(ps)>1 else nm[p],M(0,75),M(75,90),M(90,200))+' | '.join(out))
for t,D in (('MLB',m),('ours',al)): print(t,'went of 100, caught liners left out where a liner is a launch of 5 up put out at first only: '+' '.join('%.1f'%(100*D.went[(D.end.between(3,6))&(D.la<5)&(D.ev>=l)&(D.ev<h)].mean()) for l,h in EV)+' (launch under 5)')
