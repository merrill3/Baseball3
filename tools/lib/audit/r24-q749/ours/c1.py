import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v749/ours'); from lib import *
d=load(); rng=np.random.default_rng(20270102); n=len(d['y'])
gs=np.where(np.isnan(d['gs']),np.log((1-rng.random(n))*(1-rng.random(n))),d['gs'])
P=physics(d,gs); r=d['route']; keep=d['high']==0
paid=np.where(r>=3,d['ev'],np.maximum(20,P['ev'])); wr=d['ev']; y=d['y']
b=np.digitize(d['dep'],CUT); side=np.digitize(d['ins'],SC); foul=(r<6)&keep
kind=np.where(r==1,0,np.where(r==2,1,2)); KN=['glanced','backward','other foul']
def sh(m,v):  # share and error by season
    a=[100*v[m&(y==s)].mean() if (m&(y==s)).sum() else np.nan for s in (631,632,633,634)]; return '%.1f(%.1f)'%(100*v[m].mean(),np.std(a,ddof=1)/2)
print('fouls n',int(foul.sum()),' kinds share of fouls:',[ '%.1f'%(100*(foul&(kind==k)).sum()/foul.sum()) for k in range(3)])
print('all fouls hard: paid',sh(foul,paid>=95),'written',sh(foul,wr>=95))
for k in range(3): m=foul&(kind==k); print(' ',KN[k],'n',int(m.sum()),'hard paid',sh(m,paid>=95),'written',sh(m,wr>=95),'| paid>written share %.3f'%(paid[m]>wr[m]).mean(),'mean paid-written %.2f'%(paid[m]-wr[m]).mean(),'| la 10/50/90',np.percentile(d['la'][m],[10,50,90]).round(0))
print('\nBY BAND (1 deepest..6): kind: n | share of band fouls | hard paid | hard written | la 10/50/90 | contribution to band hard-foul share (points, paid)')
for j in range(6):
    F=foul&(b==j); print('band',j+1,'fouls',int(F.sum()),'hard paid',sh(F,paid>=95),'written',sh(F,wr>=95))
    for k in range(3): m=F&(kind==k); print('   %-10s n %6d | %4.1f | %s | %s | %s | %.1f'%(KN[k],m.sum(),100*m.sum()/F.sum(),sh(m,paid>=95),sh(m,wr>=95),np.percentile(d['la'][m],[10,50,90]).round(0),100*(m&(paid>=95)).sum()/F.sum()))
print('\nBY SIDE (all bands)')
for s,nm in ((2,'inside'),(1,'middle'),(0,'outside')):
    F=foul&(side==s); print(nm,'fouls',int(F.sum()),'hard paid',sh(F,paid>=95),'written',sh(F,wr>=95))
    for k in range(3): m=F&(kind==k); print('   %-10s n %6d | %4.1f | %s | %s | %s | %.1f'%(KN[k],m.sum(),100*m.sum()/F.sum(),sh(m,paid>=95),sh(m,wr>=95),np.percentile(d['la'][m],[10,50,90]).round(0),100*(m&(paid>=95)).sum()/F.sum()))
# hard glanced fouls: joint (ev, la)
hg=foul&(kind==0)&(paid>=95); print('\nhard glanced fouls (paid): n',int(hg.sum()),'la pct 5/10/25/50/75/90/95',np.percentile(d['la'][hg],[5,10,25,50,75,90,95]).round(0),'| x*R inches pct 10/50/90',np.percentile(d['x'][hg]*H['R'],[10,50,90]).round(2),'| x>0 (bat under) share %.2f'%(d['x'][hg]>0).mean(), '| abs raw met la>=90 share %.3f'%(np.abs(P['mla'][hg])>=90).mean())
print(' raw (unrolled) met la pct 5/25/50/75/95 of hard glanced',np.percentile(P['mla'][hg],[5,25,50,75,95]).round(0))
ho=foul&(kind==2)&(paid>=95); print('hard other fouls: n',int(ho.sum()),'la pct 5/10/25/50/75/90/95',np.percentile(d['la'][ho],[5,10,25,50,75,90,95]).round(0))
# la classes among hard fouls, ours
LB=[-90,-10,10,25,40,90]
for nm,m in (('hard glanced',hg),('hard other',ho),('all hard fouls',foul&(paid>=95)),('all fouls',foul),('glanced all',foul&(kind==0))):
    h=np.histogram(d['la'][m],LB)[0]; print(' la classes <-10,-10..10,10..25,25..40,40+ of',nm,(100*h/h.sum()).round(1))
# glance prob and ev ratio by x
xr=d['x']*H['R']; T_=keep&(r!=2)
print('\nby inches off center (x*R; + bat under): share glanced, mean met.ev/square.ev, paid hard share among glanced, fair hard share')
for a,c in ((-2.7,-2),(-2,-1.5),(-1.5,-1),(-1,-.5),(-.5,0),(0,.5),(.5,1),(1,1.5),(1.5,2),(2,2.7)):
    m=T_&(xr>=a)&(xr<c); g=m&(r==1); f=m&(r>=6); print('  %5.1f..%4.1f n %7d glanced %.2f ratio %.2f | glanced: hard paid %.1f written %.1f la50 %.0f | fair: hard %.1f la50 %.0f'%(a,c,m.sum(),g.sum()/m.sum(),(P['mev']/P['sev'])[m].mean(),100*(paid[g]>=95).mean(),100*(wr[g]>=95).mean(),np.median(d['la'][g]),100*(paid[f]>=95).mean() if f.sum() else np.nan,np.median(d['la'][f]) if f.sum() else np.nan))
