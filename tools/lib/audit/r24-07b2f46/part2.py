# 7b2f46 (715): part 2, ours on 713's paper B: the same table, and the ball's seconds at each bag by their parts.   python3 -I -W ignore part2.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib46 import *
proof46(); m=runners(low(mlb44())); o=low(ours46('t14')).reset_index(drop=True); X=json.load(open(W+'split44.json')); B=dict(split=X,race=True,brake=20,look=.6,after=-.08,sure=1.1); P=chances(o,B)
C='thr own rel fly cov rea cw cd s0 v0 v g'.split()
for k in (1,2,3): o['p%d'%k]=P[k-1]
r=runners(o,C+['p']); LB=(('under 25',-99,25),)+LA[:2]; q=lambda x:' '.join('%.2f'%v for v in x.quantile([.1,.5,.9]))
def line(n,z,y):
    if len(z)==0 or len(y)==0: return
    s=sh(y); e=np.hypot(s[1],np.sqrt(100*z.p.mean()*(100-100*z.p.mean())/len(z))); print('  %-28s paper %.1f of %d | t14 played %.1f | MLB %.1f (%s) %.1f of %d | %+.1f, %.1f errors'%(n,100*z.p.mean(),len(z),100*z.db.mean(),s[0],f0(s[2]),s[1],len(y),100*z.p.mean()-s[0],(100*z.p.mean()-s[0])/e if e else 0))
print('\nTHE TABLE: paper B beside MLB, each runner alone')
for b,t in ((1,None),(2,'first'),(3,'full')):
    for f,w in (((True,'all'),) if b==1 else ((True,'first taken' if b==2 else 'bases full'),(False,'first empty' if b==2 else 'not full'))):
        print('BASE %d, %s'%(b,w)); z0,y0=r[(r.b==b)&(r.f==f)],m[(m.b==b)&(m.f==f)]
        for n,lo,hi in LB: line(n,z0[(z0.la>=lo)&(z0.la<hi)],y0[(y0.la>=lo)&(y0.la<hi)])
        for p in (1,3,4,6,5): line('by '+nm46[p],z0[z0.who==p],y0[y0.who==p])
print('BASE 2, by who, first taken or not')
for p in (1,3,4,6,5): line('by '+nm46[p],r[(r.b==2)&(r.who==p)],m[(m.b==2)&(m.who==p)])
r['ball']=np.minimum(r.thr,r.own); r['ft']=r.rel+r.fly; r['cv']=r['cov']-r.tc; r['late']=r.cv-r.ft
def parts(n,z):
    own=z.own<z.thr; man=~own&(z.late>0); print('  %-14s %4d | ball %s | own foot %.2f first on %2.0f | release %.2f flight %.2f | covering man %s, %.0f ft, there before the catch %.0f | waits for: foot %.0f man %.0f throw %.0f | throw, if he were there already %.2f'%(n,len(z),q(z.ball-z.tc),(z.own-z.tc).median(),100*own.mean(),z.rel.median(),z.fly.median(),q(z.cv),z.cd.median(),100*(z.cv<0).mean(),100*own.mean(),100*man.mean(),100*(~own&~man).mean(),np.minimum(z.ft,z.own-z.tc).median()))
print('\nSECONDS AFTER THE CATCH (10th middle 90th; else the middle; shares of 100)')
for b in (1,2,3):
    z=r[r.b==b]; print('BASE %d; the catch at %s after contact'%(b,q(z.tc))); parts('all',z)
    if b>1: parts('forced',z[z.f]); parts('not forced',z[~z.f])
    for p in (1,3,4,6,5): parts('by '+nm46[p],z[z.who==p])
    print('  who covers: '+', '.join('%s %.0f'%(nm46.get(int(w)+1,'catcher'),100*s) for w,s in z.cw.value_counts(normalize=True).items()),'| his start after contact (half a reaction) %.2f'%(z.rea/2).median())
    w=back(B,z.s0.values,z.v0.values,z.v.values); print('  his way back %.2f; feet off %.1f; going %.1f of 100'%(np.median(w),z.s0.median(),100*(z.g==1).mean()))
