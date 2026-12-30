# 7b2u19 part 2: the caught curve, its width, the race's leftover luck and which term widens ours.   python3 -W ignore curve687.py > out/curve.txt
from lib687 import *; import lib673
M=lists(); O=oursT('e4',S12); l=lev5('e4'); A=l['after'][0]; TH=onto(M[M.is_throw_held==0]); mm,mo=M.d.mean(),O.d.mean()
C4=oursT('c4',S8[4:]); sides=[('MLB all',M,mm),('MLB thrown on',TH,mm),('ours e4',O,mo),('ours c4',C4,C4.d.mean())]
print('TRIES'); [print('  %-14s %6d tries; feet to go mean %.2f sd %.2f; caught %.1f'%(n,len(k),k.d.mean(),k.d.std(),100*k.out.mean())) for n,k,_ in sides]; print('  held %.1f of 100'%(100*M.is_throw_held.mean()))
print('CAUGHT OF 100 by feet from the mean %s'%(BINS,)); [print('  %-14s '%n+' | '.join('%.1f (%.1f)'%c[1:] for c in curve(k,m))) for n,k,m in sides]
h=[100*M.is_throw_held[((M.d-mm)>=c-1)&((M.d-mm)<c+1)].mean() for c in BINS]; print('  held of 100    '+' | '.join('%.1f'%v for v in h))
print('LOGISTIC: midpoint (ft from the mean), width (ft)'); W={}
for n,k,m in sides:
    f=lambda q:width(q.d,q.out,m); a=f(k); e=boot(k,f); W[n]=(a,e); print('  %-14s midpoint %+.2f (%.2f), width %.2f (%.2f) | by year or season %s'%(n,a[0],e[0],a[1],e[1],' '.join('%.2f'%f(q)[1] for _,q in k.groupby('y'))))
f=lambda q:width(q.d,q.out,mm)[1]-width(q.d[q.is_throw_held==0],q.out[q.is_throw_held==0],mm)[1]; print('  MLB all less thrown on: %+.2f (%.2f), same tries drawn'%(f(M),boot(M,f)))
print('THE RACE, probit on tries thrown on: seconds of luck left over')
def race(k,pop='pop'): k=k[k[pop].notna()]; b,s=reg([k[pop]-1.95,k.d-56,k.sp-28],k.out,'probit'); return b,s,len(k)
TH['popm']=TH.groupby('g')['pop'].transform('mean'); O['popm']=O['pop']
for n,k,pop in (('MLB, the try\'s pop',TH,'pop'),('MLB, the catcher\'s mean pop',TH,'popm'),('ours',O,'pop')):
    b,s,N=race(k,pop); v=np.nanmean(k.sp); print('  %-28s n %d | a second of pop %+.2f (%.2f) -> luck %.3f s (%.3f) | a foot %+.4f (%.4f) -> %.2f ft | a ft/s %+.3f (%.3f) | a foot is worth %.4f s of pop'%(n,N,b[1],s[1],-1/b[1] if b[1]<0 else 1/b[1],s[1]/b[1]**2,b[2],s[2],1/b[2],b[3],s[3],b[2]/b[1]))
k=TH[TH['pop'].notna()]; print('  MLB pop: sd %.3f over tries, within a catcher-season %.3f; with feet to go r %+.3f | ours: sd %.3f, r %+.3f'%(k['pop'].std(),(k['pop']-k.popm).std(),np.corrcoef(k['pop'],k.d)[0,1],O['pop'].std(),np.corrcoef(O['pop'],O.d)[0,1]))
k=M[M.s.notna()]; print('  the lists\' seconds to go: r with feet %.3f; on feet and speed a line leaves sd %.4f s; a foot %.4f s'%(np.corrcoef(k.s,k.d)[0,1],(lambda X:(k.s-X@np.linalg.lstsq(X,k.s,rcond=None)[0]).std())(np.column_stack([np.ones(len(k)),k.d,k.sp,k.d**2,k.d*k.sp])),np.polyfit(k.d,k.s,1)[0]))
print('OUR TERMS AFTER THE CATCH: sd in seconds, and in feet at %.1f ft/s'%O.vc.mean())
ld=l['path']-O.lead; dv=l['adapt']*(crun(ld,27.5)-crun(ld,O.v)); late=(1-l['at'])*dv; X=np.column_stack([np.ones(len(O)),O.d,O.d**2]); sr=(O.s-X@np.linalg.lstsq(X,O.s,rcond=None)[0]); vc=O.vc.mean()
T={'exchange':O.xfer,'throw':O.thr,'pop (both)':O['pop'],'battery\'s answer after the catch':late,'seconds to go at the same feet (speed and that answer)':sr}
for n,x in T.items(): print('  %-54s %.4f s, %.2f ft'%(n,x.std(),x.std()*vc))
print('  %-54s %.4f s, %.2f ft'%('the coin (after)',A,A*vc)); print('  cover binds on %.1f of 100; the tag is a constant'%0) if 0 else print('  the tag is a constant; the cover never binds (why687.py)')
P=lambda m,a=A,lv=0:ndtr(-(m+lv)/a); p0=P(O.m); print('  odds check: mean odds %.2f, caught %.2f'%(100*p0.mean(),100*O.out.mean()))
ow=width(O.d,p0,mo); print('WIDTH FROM THE ODDS: %.2f'%ow[1]); 
for n,q in (('pop at its mean',P(O.m-(O['pop']-O['pop'].mean()))),('seconds to go read from feet alone',P(O.m+sr)),('both',P(O.m+sr-(O['pop']-O['pop'].mean())))): print('  %-36s %.2f'%(n,width(O.d,q,mo)[1]))
for a in (.12,.14,.16,.18,.20): print('  coin at %.2f, the total kept: %.2f'%(a,width(O.d,P(O.m,a,lib673.brentq(lambda v:P(O.m,a,v).mean()-p0.mean(),-1,1) if hasattr(lib673,'brentq') else __import__('scipy.optimize',fromlist=['x']).brentq(lambda v:P(O.m,a,v).mean()-p0.mean(),-1,1)),mo)[1]))
print('SECOND READING: width by thirds (low, middle, high)')
for c in ('pop','sp'):
    for n,k,m in (sides[1],sides[2]):
        k=k[k[c].notna()].reset_index(drop=True); t=pd.qcut(k[c].rank(method='first'),3,labels=False); r=[]
        for i in range(3): q=onto(k[t==i].reset_index(drop=True)); f=lambda z:width(z.d,z.out,m)[1]; r.append('%.2f (%.2f)'%(f(q),boot(q,f,60)))
        print('  by %-4s %-14s %s'%(c,n,' | '.join(r)))
