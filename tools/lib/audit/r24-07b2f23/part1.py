# 7b2f23 (692), part 1: hits (and errors) on balls each of the four had.   python3 -I -W ignore part1.py
import sys; sys.path.insert(0,'.'); from lib23 import *
m=mlb23(); m=m[m.la<10]; o=us(); k=1000
print('low balls: MLB %d, ours %d; k of our hits by the four:'%(len(m),len(o)),o[o.hit&o.man.between(3,6)].groupby('k').size().to_dict())
o['kind']=np.where(o.k!=2,'nothrow',np.where(o.base!=1,'other base',np.where(o.lost>0,np.where(o.clean>0,'misplay, cost it','misplay, beaten anyway'),'race')))
def row(n,fm,fo,wm=lambda d:d.ev>0,wo=lambda d:d.ev>0):
    a=yr(lambda d:k*(fm(d)&wm(d)).sum()/wm(d).sum(),m); b=yr(lambda d:k*(fo(d)&wo(d)).sum()/wo(d).sum(),o); return '%s MLB %.1f (%s) ours %.1f = %+.1f (%.1f)'%(n,a[0],' '.join('%.1f'%v for v in a[2]),b[0],b[0]-a[0],np.hypot(a[1],b[1]))
for p,n in N4:
    print('\n'+n); h=lambda d:(d.man==p)&d.hit
    print(row('  had',lambda d:d.man==p,lambda d:d.man==p)); print(row('  hits',h,h)); print(row('  errors',lambda d:(d.man==p)&d.err,lambda d:(d.man==p)&d.err))
    a=o[(o.man==p)&o.hit]; print('  ours by kind, of 1,000 low balls:',{x:round(k*len(g)/len(o),2) for x,g in a.groupby('kind')},'of 100 his hits:',{x:round(100*len(g)/len(a)) for x,g in a.groupby('kind')})
    r=a[a.kind=='race']; print('  race lost by, s:',pct(r.t1-r.tb),'| misplays of 100 balls he threw on: %.1f'%(100*(o[(o.man==p)&(o.k==2)].lost>0).mean()))
    t=o[(o.man==p)&(o.k==2)&(o.lost==0)]; print('  stop to release to first, no misplay, s:',pct(t.up-t.T0+t.xfer+t.ran-t.hurry),'| of it transfer',pct(t.xfer),'run',pct(t.ran),'hurry',pct(t.hurry),'| throw',pct(t.tht),'| stop at',pct(t.T0),'| margin',pct(t.tb-t.t1))
    print(' by exit speed (of 1,000 low balls):')
    for lo,hi in ((0,70),(70,85),(85,95),(95,130)): f=lambda d:h(d)&(d.ev>=lo)&(d.ev<hi); kk=a[(a.ev>=lo)&(a.ev<hi)]; q=lambda d:100*d[(d.man==p)&(d.ev>=lo)&(d.ev<hi)].hit.mean(); print(row('  %d'%lo,f,f),'| of 100 he had %.1f, %.1f | race %.1f misplay %.1f'%(q(m),q(o),k*(kk.kind=='race').sum()/len(o),k*kk.kind.str.startswith('mis').sum()/len(o)))
    print(' by the batter\'s time (of 1,000 low balls by such batters):'); E3=np.nanpercentile(m.h2f,[100/3,200/3])
    for lo,hi,z in ((0,E3[0],'fast'),(E3[0],E3[1],'middle'),(E3[1],99,'slow')): w=lambda d:(d.h2f>=lo)&(d.h2f<hi); kk=o[w(o)]; ka=kk[(kk.man==p)&kk.hit]; print(row('  '+z,h,h,w,w),'| race %.1f misplay %.1f'%(k*(ka.kind=='race').sum()/len(kk),k*ka.kind.str.startswith('mis').sum()/len(kk)))
print('\nthirds cut at',E3,'; share of balls: MLB',[round((m.h2f<e).sum()/m.h2f.notna().sum(),2) for e in E3],'ours',[round((o.h2f<e).mean(),2) for e in E3],'| batter seconds 10 50 90: MLB',pct(m.h2f.dropna()),'ours',pct(o.h2f))
