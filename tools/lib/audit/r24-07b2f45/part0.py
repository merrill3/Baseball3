# 7b2f45 (714): part 0 and part 1. Two of 100 gone and of 100 chances in plan.md's bands, MLB beside t14, our margins; the spread by the batter's time; who turned it; the seconds each band asks for.   python3 -I -W ignore part0.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib45 import *; from scipy.optimize import brentq,minimize
proof(['t14']); M=M_(); O=O_(); f=lambda t:'%5.1f (%s) %.1f'%(t[0],f0(t[2]),t[1]) if t[2] else '   -'
def line(t,a,b):
    A=[v_(M[a],M[a].two),v_(O[b],O[b].two)]; i,j=a&M.went.values,b&O.went.values; B=[v_(M[i],M[i].two),v_(O[j],O[j].two)]; C=[v_(M[a],M[a].went),v_(O[b],O[b].went)]; s=lambda x:'%+5.1f%s'%(x[1][0]-x[0][0],'*' if abs(x[1][0]-x[0][0])>2*np.hypot(x[0][1],x[1][1]) else ' ')
    q=O.mr.values[b&O.rl.values]; q=q[~np.isnan(q)]; r=np.percentile(q,[10,50,90]) if len(q)>20 else [np.nan]*3
    print('%-24s %5d %5d | chances %s | %s | %s | gone %s | %s | %s | went %5.1f %5.1f %s | margin %+.2f %+.2f %+.2f'%(t,a.sum(),b.sum(),f(A[0]),f(A[1]),s(A),f(B[0]),f(B[1]),s(B),C[0][0],C[1][0],s(C),*r))
NM={3:'first',4:'second',5:'third',6:'short',1:'pitcher'}; F4=[3,4,5,6]
for p in (3,4,5,6,1): line(NM[p],sel(M,p),sel(O,p))
line('the four',sel(M,F4),sel(O,F4))
for t,a,b in FT: line('the four, '+t+' ft',sel(M,F4,f=(a,b)),sel(O,F4,f=(a,b)))
for t,a,b in SP: line('the four, '+t,sel(M,F4,(a,b)),sel(O,F4,(a,b)))
for L in (0,1): line('the four, bat '+'RL'[L],sel(M,F4)&(M.L==L).values,sel(O,F4)&(O.L==L).values)
for p in (4,6):
    for g,(a,b) in (('<30',(0,30)),('30-45',(30,45))):
        for t,e in (('<75',(0,75)),('75-90',(75,90)),('90+',(90,200))): line('%s %s ft %s'%(NM[p],g,t),sel(M,p,e,(a,b)),sel(O,p,e,(a,b)))
for t,a,b in SP: line('first '+t,sel(M,3,(a,b)),sel(O,3,(a,b)))
print('\nturned of 100 outs at second (sorted by who did it: read only)')
O['piv']=np.where(O.self,0,np.where(O.end.isin([4,3,1]),6,4)); 
for p,t,e in ((4,'second, of short\'s feeds',6),(6,'short, of second\'s feeds',4),(0,'second himself',4),(0,'short himself',6),(4,'second, others\' feeds',[3,5,1]),(6,'short, others\' feeds',[3,5,1])):
    a,b=sel(M,e)&M.out2.values&(M.piv==p).values,sel(O,e)&O.out2.values&(O.piv==p).values&(p==0 or not isinstance(e,list)); x,y=v_(M[a],M[a].two),v_(O[b],O[b].two); print('%-24s %5d %5d | %s | %s | %+.1f'%(t,a.sum(),b.sum(),f(x),f(y),y[0]-x[0]))
print('\nspread: probit of turned on the batter\'s time (feeds, out at second): sd of the margin, seconds; the level at the mean')
def prob(x,y):
    x=x-x.mean(); g=lambda b:-np.log(np.clip(np.where(y,norm.cdf(b[0]+b[1]*x),1-norm.cdf(b[0]+b[1]*x)),1e-9,1)).sum(); r=minimize(g,[.5,2.],method='Nelder-Mead').x; rs=np.random.default_rng(1); B=[]
    for _ in range(30): i=rs.integers(0,len(x),len(x)); X,Y_=x[i],y[i]; B.append(minimize(lambda b:-np.log(np.clip(np.where(Y_,norm.cdf(b[0]+b[1]*X),1-norm.cdf(b[0]+b[1]*X)),1e-9,1)).sum(),r,method='Nelder-Mead',options=dict(xatol=1e-2,fatol=.05)).x[1])
    return r[1],np.std(B),1/r[1]
for t,a,b in SP+[('all',0,200)]:
    i=sel(M,F4,(a,b))&M.out2.values&~M.self.values&M.h2f.notna().values; j=sel(O,F4,(a,b))&O.rl.values&O.out2.values&~O.self.values; z=O[j]; x=M[i]; A=prob(x.h2f.values,x.two.values); B=prob((z.tb-z.late).values,z.two.values); print('%-9s slope MLB %.2f (%.2f), sd %.2f | ours %.2f (%.2f), sd %.2f | batters\' own sd %.3f, %.3f'%((t,)+A+B+(x.h2f.std(),(z.tb-z.late).std())))
print('\nPART 1. ours, mean seconds from the bat on relays (ball at second; waited; turn from ball to release; flight; batter; margin) and the seconds to take off every relay for MLB\'s two of 100 chances')
def p1(t,a,b):
    z=O[b&O.rl.values]; T=100*M[a].two.mean(); z0=O[b]; h=lambda s:100*replay(z0,off=s)[0].mean()-T; c=h(0.); 
    try: s=brentq(h,-1.5,1.)
    except ValueError: s=np.nan
    print('%-24s %.2f %.2f %.2f %.2f %.2f %+.2f | self %2.0f%% | paper %.1f for %.1f, shift %+.2f s'%(t,z.tball.mean(),z.wait[~z.self].mean(),np.maximum(.2,z.turnlen).mean(),z.fly.mean(),z.tb.mean(),z.mr.mean(),100*z.self.mean(),c+T,T,s))
for p in (4,6):
    for g,(a,b) in (('<30',(0,30)),('30-45',(30,45)),('45+',(45,999))):
        for t,e in (('<75',(0,75)),('75+',(75,200))): p1('%s %s ft %s'%(NM[p],g,t),sel(M,p,e,(a,b)),sel(O,p,e,(a,b)))
for t,a,b in SP: p1('first '+t,sel(M,3,(a,b)),sel(O,3,(a,b)))
p1('third',sel(M,5),sel(O,5)); p1('pitcher',sel(M,1),sel(O,1))
