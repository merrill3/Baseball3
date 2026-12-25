# The collision's own spin beside 507's fitted rule (under = launch - 12.7 - .44 x (attack - 9)), on an arm's balls in play of 80+ mph at 5 to 45 degrees.   SCR=.. PIT=.. python3 spin15c.py ARM SEED
import sys,os,numpy as np; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../r24-04b19']; from lib19 import ours,PIT
n,s=sys.argv[1:3]; q=np.fromfile(f'{PIT}/{n}-{s}.s16','<f4').reshape(-1,8); d=ours(n,[int(s)]).iloc[q[:,0].astype(int)]; ev,ip,t=d.ev.values,d.inplay.values,d.t.values; k=ip&(ev>=80)&(q[:,3]>5)&(q[:,3]<45); la,at,sp=q[k,3],q[k,4],q[k,5]*115.9
X=np.column_stack([la,at-9,np.ones(k.sum())]); b,*_=np.linalg.lstsq(X,sp,rcond=None); u=la-12.7-.44*(at-9)
print('collision (minus = backspin), rpm = %.0f x (launch - %.1f - %.2f x (attack - 9)); 507: zero at 12.7, weight .44; agreement (r) between the two %.3f, line alone %.3f'%(b[0],-b[2]/b[0],-b[1]/b[0],np.corrcoef(u,sp)[0,1],np.corrcoef(X@b,sp)[0,1]))
print('by launch 5 10 15 20 25 30 35 40: collision rpm, 507 degrees of under x %.0f'%b[0]); print(' '.join('%5.0f'%sp[(la>=a)&(la<a+5)].mean() for a in range(5,45,5))); print(' '.join('%5.0f'%(b[0]*u[(la>=a)&(la<a+5)]).mean() for a in range(5,45,5)))
ty=t[k]; print('left over by type, rpm (what the pitch\'s own spin gives):',' '.join('%s %+.0f'%(T,(sp-X@b)[ty==i].mean()) for i,T in enumerate('FF SI FC SL ST CU CH FS'.split())))
