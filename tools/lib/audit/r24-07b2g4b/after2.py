# 7b2g4b (731): chosen after after.py was seen: how much of the soft excess to pull each aim and fielder carries; the strays' own lean to pull off.   python3 -I -W ignore after2.py (after part12.py)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib731 import *
m,o=mlb(),ours(); m=m[~m.high&m.la.notna()&m.ev.notna()&m.p.notna()&(m.la<10)].reset_index(drop=True); P=pd.read_pickle(W+'/p12.pkl'); D=m[P['hb']].reset_index(drop=True); tr,be=P['tr'],P['be']; O=o[~o.high&(o.la<10)].reset_index(drop=True); D['off'],O['off']=-D.u,-O.u
C=json.load(open(H+'/../r24-07b2pt1/arms/joined.json'))['SWING.steer']; sf=lambda x:3*np.log1p(np.exp(x/3)); mid=C['A']+C['bat']*D.ad+C['inside']*D.ins-C['topped']*D.u-(C['under']-C['topped'])*sf(D.u)
BB=((-99,55,'under 55'),(55,65,'55 to 65'),(65,75,'65 to 75'),(75,95,'75 to 95'),(95,199,'95 up')); ev=D.ev.values
n6=[(R,a,b) for R in (True,False) for a,b in ((-99,75),(75,95),(95,199))]
for a,b in ((-99,65),(65,75)):
    k=(ev>=a)&(ev<b); ex=(be[:,k]>0).mean()-(tr[:,k]>0).mean(); c=lambda i:100*((be[:,i]>0).mean()-(tr[:,i]>0).mean())*i.sum()/k.sum()/(100*ex)
    print('%d to %d mph, excess pulled past 0: %.1f of 100; carried by aim under 10, 10 to 30, 30 to 51, past 51:'%(a,b,100*ex),' '.join('%.2f'%c(k&((mid>=x)&(mid<y)).values) for x,y in ((-199,10),(10,30),(30,51),(51,199))),'| by catcher, pitcher, infielders, outfield:',' '.join('%.2f'%c(k&D.man.isin(g).values) for g in ((2,),(1,),(3,4,5,6),(0,7,8,9))))
st=dict(C['stray'],mid=0); z=bench(D,[dict(set=dict(stray=st)),dict(set=dict(stray=dict(C['stray'],at=-99)))],8)[0]
print('strays\' lean to pull off (12.4 to 0): what it moves, 10 25 50 75 90 | bench with it less real | bench less real')
for R,a,b in n6+[(R,a,b) for R in (True,False) for a,b in ((-99,55),(55,65),(65,75))]:
    i=(ev>=a)&(ev<b)&(D.R==R).values; q=lambda p:marks(p[:,i],D.y.values[i])[0]; r,w,v=q(tr),q(be),q(z[0]); print('  %-5s %3d to %3d %s | %s | %s'%('right' if R else 'left',a,b,T(v-w,'%+5.1f'),T(v-r,'%+5.1f'),T(w-r,'%+5.1f')))
i=(ev<65)&(mid>51).values; print('aimed past 51, under 65 mph: real 10 25 50 75 90 %s, share pulled %.0f; the bell alone (no strays) %s'%(T(np.percentile(tr[:,i],Q)),100*(tr[:,i]>0).mean(),T(np.percentile(z[1][:,i],Q))))
