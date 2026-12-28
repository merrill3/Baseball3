# 7b2h3 (563): the same fit on the clocks read against themselves (found after fit.py: the stopwatch's answer less its lean on ourselves hardly changes from arm to arm now, g3 to s125; the race's lean is not one size either). The race: MLB's hands on a rule less what the same clock reads on our own field with a rule of the same kind; one level free.   python3 -W ignore fit4.py
from lib63 import *
TG=np.array([1.875,1.77,1.62,1.725,1.51]); ER=np.array([.03,.03,.03,.03,.03]); STEEP=1.98
def s2(r): return (((r[:5]-TG)/ER)**2).sum()
c=np.r_[.1,.125,.15,.175,.2]; SH=[('constant, rim',lambda x,v:dict(rim=1,loss=x),(1,))]+[('speed^%d, rim'%p,(lambda p:lambda x,v:dict(rim=1,loss=x,by=[95,9,p]))(p),(1,)) for p in (1,2,3)]+[('flat to v0, then ^%d, %s'%(p,'rim' if m else 'as built'),(lambda p,m:lambda x,v:dict(rim=m,loss=x,by=[v,9,p,x]))(p,m),(80,85,90,95,100,110)) for p in (1,2) for m in (1,0)]
SH+=[('constant and circle, rim',lambda x,v:dict(rim=1,loss=x,circle=[13,v]),(.05,.1,.15,.2)),('speed^2 and circle, rim',lambda x,v:dict(rim=1,loss=x,by=[95,9],circle=[13,v]),(.05,.1,.15))]
A=[(n,x,v,f(x,v)) for n,f,V in SH for x in (c if n!='constant, rim' else np.r_[.15,.2,.225,.25,.275,.3]) for v in V]; R=secs([a[3] for a in A],'d')
print('targets: %s; left out: 100 up, -30 to -20 %.2f. Three best of each shape: misfit | ours less target in the five | steep, less target | MLB\'s hands on it at 40 60 70 80 mph'%(TG,STEEP))
for n,_,_ in SH:
    k=sorted([(s2(r),a[1],a[2],r) for a,r in zip(A,R) if a[0]==n],key=lambda z:z[0]); w=[z for z in k if z[0]<k[0][0]+4]; print(n,'| within 4 of the best: loss %.3f to %.3f, second number %s to %s'%(min(z[1] for z in w),max(z[1] for z in w),min(z[2] for z in w),max(z[2] for z in w)))
    for z in k[:3]: print('   %.3f, %-5s %6.1f | %s | %+.2f | %s'%(z[1],z[2],z[0],' '.join('%+.2f'%v for v in z[3][:5]-TG),z[3][5]-STEEP,' '.join('%.2f'%v for v in RM-z[3][6:])))
