# 7b2g4g (752) part 3: two strikes by bat speed; the bat's speed by depth with strikes apart.   python3 -I -B -W ignore part3.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib752 import *
m,o=both(); ZN=lambda q:(q.ins.abs()<=.83)&q.z.between(1.5,3.5)
M,U=prep(m),prep(o); print('two-strike share of swings by step of bat speed over the own mean'); row('step',STEP,'%+5d')
for n,f in (('all swings',lambda q:q.res>=0),('touched',lambda q:q.res>0),('missed',lambda q:q.res==0)):
    for a,q in (('MLB ',M),('ours ',U)): x=q[f(q)].reset_index(drop=True); y=100.*x.two.values; t=steps(y,x); row(a+n,t[:,0]); row('   error',t[:,1]); print('     whole %.1f (%.1f); from -6 to +6 %+.1f (%.1f)'%(*sh(y,x),*rise(y,x,-6,6)))
print('\nbat speed less the own mean, two strikes less under two, mph (error), same batter:')
def gap(q):
    def one(q): g=q.groupby(['unit','two']).d.agg(['mean','size']).unstack().dropna(); w=1/(1/g['size'][False]+1/g['size'][True]); return ((g['mean'][True]-g['mean'][False])*w).sum()/w.sum()
    Y=[one(q[q.y==y]) for y in sorted(q.y.unique())]; return one(q),np.std(Y,ddof=1)/np.sqrt(len(Y))
for n,f in (('all swings',lambda q:q.res>=0),('fastballs in the zone',lambda q:(q.kind==0)&ZN(q)),('slow pitches in the zone',lambda q:(q.kind>0)&ZN(q))): print('  %-26s MLB %+.2f (%.2f) | ours %+.2f (%.2f)'%(n,*gap(M[f(M)]),*gap(U[f(U)])))
Mt,Ut=prep(m[m.res>0].reset_index(drop=True),'touched'),prep(o[o.res>0].reset_index(drop=True),'touched')
def depth(q,c='dep'): q=q.assign(s=np.digitize(q[c],ED)-1); return q[q.s.between(0,11)].reset_index(drop=True)
def line(q,c='d'): return [q[c][q.s==j].mean() if (q.s==j).sum()>=30 else np.nan for j in range(12)]
def fall(q,c='d'): # step 45-48 less step 33-36
    k=q.assign(k=q.s); return rise(k[c].values.astype(float),k,7,11)
print('\nTOUCHED balls: bat speed less the own mean (over touched), by 3-inch depth step from 12; last: 45-48 less 33-36 (error)'); row('inches',ED[:12],'%5d')
for zn,zf in (('fastballs, all',lambda q:q.kind==0),('fastballs in the zone',lambda q:(q.kind==0)&ZN(q)),('slow pitches, all',lambda q:q.kind>0)):
    for sn,sf in (('pooled',lambda q:q.st>=0),('under two',lambda q:~q.two),('two strikes',lambda q:q.two)):
        for a,q in (('MLB',Mt),('ours',Ut)): x=depth(q[zf(q)&sf(q)]); row('%s, %s'%(a,sn),line(x),'%+5.2f'); print('   %-22s fall %+.2f (%.2f) | n in the last step %d'%(zn,*fall(x),(x.s==11).sum()))
    for a,q in (('MLB',Mt),('ours',Ut)): x=depth(q[zf(q)]); row(a+' two-strike share',[100*x.two[x.s==j].mean() for j in range(12)])
print('\nOURS only: every swing by where the bat would have met the ball on its timing (missed ones in), own mean over all swings; then the miss share there'); row('inches',ED[:12],'%5d')
for zn,zf in (('fastballs, all',lambda q:q.kind==0),('fastballs in the zone',lambda q:(q.kind==0)&ZN(q)),('slow pitches, all',lambda q:q.kind>0)):
    x=depth(U[zf(U)],'meets'); t=x[x.res>0].reset_index(drop=True); print(zn)
    for n,q in (('touched only',t),('with the misses in',x),('   the misses',x[x.res==0].reset_index(drop=True))): row(n,line(q),'%+5.2f'); print('      fall %+.2f (%.2f)'%fall(q))
    u=x.assign(h=100.*(x.res==0)); row('miss share',line(u,'h')); x['rest']=x.d-(x.dv-x.dvT); x['arc']=x.dv-x.dvT; row('all swings: arc part',line(x,'arc'),'%+5.2f'); row('all swings: the rest',line(x,'rest'),'%+5.2f'); z=x.assign(hz0=x.hz-x.hz.mean()); row('hitters\' own speed there',line(z,'hz0'),'%+5.2f')
    t=t.assign(rest=t.d-(t.dv-t.dvT)); row('touched: the rest',line(t,'rest'),'%+5.2f')
