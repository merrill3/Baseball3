# 7b2f33 (702), part 1 on paper: the two forms on nine rows, the choice by plan.md's rule, then the flat failure; writes arms/t9.json.   python3 -I -W ignore fit33.py
import os,sys,json; H=os.path.dirname(os.path.abspath(sys.argv[0])); sys.path.insert(0,H); from lib33 import *
proof(['t8']); m=F1(mlb27()); o=F1(ours33(mlb26(),'t8')); rc=CUTS(m); KM,KO=masks(m,rc),masks(o,rc); M=nine(m,m.went.values*1.,KM); now=(1.,.1012,.0297)
q=((o.f31==1)&(o.inf==1)&o.end.isin([4,5,6])).values; g=go33(o,'A',now); print('replayed at t8\'s numbers against played, balls that differ: %d of %d; clock off by at most %.4f s'%(np.abs(g-o.went.values)[q].sum(),q.sum(),np.abs(o.run-o.go-clock(90-o.s0.values,o.spd.values,o.v0.values))[q].max()))
print('runner\'s sprint on first, mean and sd: MLB %.2f %.2f; ours %.2f %.2f; slow and fast third of 100: MLB %s, ours %s'%(m.r1[four(m)].mean(),m.r1[four(m)].std(),o.spd[four(o)&(o.inf==1)].mean(),o.spd[four(o)&(o.inf==1)].std(),*[' '.join('%.0f'%(100*np.mean(th(d,rc)[four(d)&(th(d,rc)>=0)]==j)) for j in (0,2)) for d in (m,o)]))
show=lambda n,R:print('%-8s'%n+' '.join('%.1f'%r[0] for r in R)+('  misfit %.1f'%mis(M,R) if R is not M else '   errors '+' '.join('%.1f'%r[1] for r in R)))
print('rows: second, third, short, each under 75 and 75 to 90; slopes by speed'); show('MLB',M); show('t8',nine(o,g,KO)); R={}
for f,b in (('A',[(0,1)]),('B',[(.001,1.5)])):
    s=differential_evolution(lambda x:mis(M,nine(o,go33(o,f,x),KO)),b+[(-1.,1.2),(-.1,.3)],seed=5,popsize=12,maxiter=45,tol=1e-6); x=[float(round(v,4)) for v in s.x]; r=nine(o,go33(o,f,x),KO); R[f]=(mis(M,r),x); show('('+f+')',r); print('   at',x,'errors off:',' '.join('%+.1f'%z for z in Z9(M,r)))
ch='A' if R['A'][0]-R['B'][0]<=2 else 'B'; print('chosen by the rule:',ch); w=won(m[four(m)]); A=pc(w,O2); F=four(o); rr=race(o); fed=o.car2.values==0
for f in 'AB':
    g=go33(o,f,R[f][1]); w0=(g*rr)[F].sum()/g[F].sum(); wf=(g*rr*fed)[F].sum()/g[F].sum(); fl=max(0,(w0-A[0]/100)/wf); out=rr*(1-fl*fed); t=th(o,rc)
    print('(%s) out of 100 gone: MLB %.2f (%.2f); by the true race alone %.2f; fail %.4f; then by the runner\'s third %s'%(f,A[0],A[1],100*w0,fl,' '.join('%.1f'%(100*(g*out)[F&(t==j)].sum()/g[F&(t==j)].sum()) for j in range(3))))
    print('    went by the runner, slow and fast, by speed: '+'; '.join('%.1f %.1f'%tuple(val(g[k],o.y.values[k])[0] for k in p) for p in KO[1])+'   MLB '+'; '.join('%.1f %.1f'%tuple(val(m.went.values[k]*1.,m.y.values[k])[0] for k in p) for p in KM[1]))
    if f==ch: fail=float(round(fl,4))
x=R[ch][1]; d=json.load(open(W+'arms/t8.json')); d['BALL.two.bar']=dict(at=x[1],feet=x[2]); d['BALL.two.fail']=fail; d['BALL.two.lostFC']=True
if ch=='A': d['BALL.two.know']=x[0]
else: d['BALL.two.bar']['sd']=x[0]
for p in (H+'/arms/t9.json',W+'arms/t9.json'): json.dump(d,open(p,'w'))
print({k:d.get(k) for k in ('BALL.two.know','BALL.two.bar','BALL.two.fail','BALL.two.lostFC')})
