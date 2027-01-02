# 7b2g4g (752), chosen after parts 1 to 5 were seen: the held miss share by pitch kind; exit speed of fouls and fair balls by bat speed; glanced balls.   python3 -I -B -W ignore after2.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib752 import *
m,o=both(); M,U=prep(m),prep(o); print('miss share inside speed class, side, height, strikes, by kind; the mean to +4 and to +6 (error of the second)'); row('step',STEP,'%+5d')
for k in range(3):
    for n,q in (('MLB',M),('ours',U)): x=q[q.kind==k].reset_index(drop=True); b,r=held(100.*(x.res==0).values,x); row(n+' '+KN[k],b); print('      to +4 %+.1f | to +6 %+.1f (%.1f) | -6 to the mean %+.1f'%(b[12]-b[8],*r,b[8]-b[2]))
x=U[U.kind==0]; print('\nours, fastballs: miss share by bat speed step and how the timing was (ms; minus: early, plus: late)'); row('step',STEP,'%+5d')
for a,b in ((-99,-30),(-30,-15),(-15,-5),(-5,5),(5,15),(15,30),(30,99)): z=x[(x.tm>=a)&(x.tm<b)]; row('%d to %d'%(a,b),[100*(z.res[z.k==s]==0).mean() if (z.k==s).sum()>=30 else np.nan for s in STEP]); row('   share of the step',[100*(z.k==s).sum()/(x.k==s).sum() for s in STEP])
print('\nmedian exit speed by bat speed step'); row('step',STEP,'%+5d')
M=M[M.ev.notna()|(M.res==0)].reset_index(drop=True); g=lambda q,c:[q[c][q.k==s].median() for s in STEP]
def line(t,a,c,b): x,y=g(a,'ev'),g(b,c); row(t+' MLB',x); row(t+' ours',y); row('   ours less MLB',np.array(y)-np.array(x),'%+5.1f')
line('fair',M[M.res==2],'ev',U[U.res==2]); line('fouls as written',M[M.res==1],'ev',U[U.res==1]); line('fouls, losses paid',M[M.res==1],'evp',U[U.res==1]); line('fouls not glanced',M[M.res==1],'ev',U[(U.res==1)&(U.route>2)])
print('\nhard (95 up) fouls of 100 swings by step'); row('MLB',[100*((M.res==1)&(M.ev>=95))[M.k==s].mean() for s in STEP]); row('ours as written',[100*((U.res==1)&(U.ev>=95))[U.k==s].mean() for s in STEP]); row('ours paid',[100*((U.res==1)&(U.evp>=95))[U.k==s].mean() for s in STEP]); print('hard fair of 100 swings by step'); row('MLB',[100*((M.res==2)&(M.ev>=95))[M.k==s].mean() for s in STEP]); row('ours',[100*((U.res==2)&(U.ev>=95))[U.k==s].mean() for s in STEP])
t=o[o.res==1]; print('\nour fouls: glanced %.1f of 100, backward %.1f, beaten down %.1f, uncaught in the air or past the line %.1f'%tuple(100*t.route.isin(r).mean() for r in ((1,),(2,),(3,),(4,5))))
