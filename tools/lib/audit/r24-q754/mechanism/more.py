import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v754/mechanism'); from sim import *
import sim
ms=r==0; print('missed swings %d; by timing alone (|tm|>80 ms) %d = %.1f of 100 misses'%(ms.sum(),int(((d['bytime']==1)&ms).sum()),100*((d['bytime']==1)&ms).mean()/ms.mean()))
fo=(r>0)&(r<6); print('fouls %d: glanced %.1f, backward %.1f, beaten down %.1f, by the lines %.1f of 100'%(fo.sum(),*(100*(r==j).sum()/fo.sum() for j in (1,2,3)),100*((r==4)|(r==5)).sum()/fo.sum()))
# reach at a perfectly timed swing by push (fastballs, |tm|<3)
R0=np.zeros(N); near0=np.abs(d['tm']-O['at'])<1.0
for ty in range(3): j=(t_==ty); R0[j]=np.percentile(d['reach'][j&near0],50)
j=fb&(np.abs(d['tm'])<3)
for lo,hi in ((-9,-3),(-1,1),(3.0,3.2)): i=j&(d['push']>=lo)&(d['push']<=hi); print('   fastballs within 3 ms of on time, push %s..%s: reach / its best, median %.3f ; missed %.1f of 100 (n %d)'%(lo,hi,np.median(d['reach'][i]/R0[i]),100*(r[i]==0).mean(),i.sum()))
# H5: what MLB's chase slowing would do to each hitter's own mean (regions as 752a: above, below, away, in; outside the zone)
use2=use; ab=d['z']>3.5; be=d['z']<1.5; aw=(d['ins']<-.83)&~ab&~be; inn=(d['ins']>.83)&~ab&~be
print('share of swings above %.1f below %.1f away %.1f in %.1f ; own-mean d there now: %+.2f %+.2f %+.2f %+.2f'%(*(100*x[use2].mean() for x in (ab,be,aw,inn)),*(dd[use2&x].mean() for x in (ab,be,aw,inn))))
shift=sum(x[use2].mean()*dl for x,dl in ((ab,-2.78+1.13),(be,-.05+1.40),(aw,-1.84+.99),(inn,.12+.94))); print('giving those four regions MLB\'s mean (752a) moves the average hitter\'s own mean by %+.2f mph'%shift)
print('within-unit sd of d, ours: all swings %.2f, fastballs in the heart %.2f'%(dd[use].std(),dd[heart].std()))
# goal J's lever on goal T's rows: the free draw along the bat cut down (along.sd x .5, x 0), swings touched as recorded
print('MLB target                                     slope/mph same pitch: miss +1.27 foul -2.30 fair +1.03 | heart -6,0,+6: miss  9.2   ..  17.0  foul 61.9   ..  32.4  fair 28.9   ..  50.7')
report('ours, port',*outcome()[:3])
def alt(f,tipmul=1.0):
    sp=A['at']+A['per']*(d['out0']-30)-A['foot']*d['ins']-A['up']*(d['z']-2.4)+A['sd']*f*zA; en=1/(1+np.exp(-(sp-A['end'][0])/A['end'][1]))
    mo=past_of(en,out1); wi=(1+A['wide']*en)
    x,q=place(d['woff'],d['mean'],d['wide'],d['reach'],mo,wi,d['usual'],aim,d['lk'],d['csd']); pk=keep(x); miss=r==0
    pf=np.where(miss,0,pk*pfair(d['dep'],x)); pm=miss*1.; return pm,1-pm-pf,pf
for f in (.5,0.): report('J\'s lever: draw along the bat x%.1f'%f,*alt(f))
tfb=fb&touched; print('share of touched fastballs past half-way into the bat\'s end now: %.1f of 100'%(100*(end[tfb]>.5).mean()))
