from mech import *; q=mlbf((2025,),n=60000); di,xx,e=solve(q,q.h.values); s=((di-q.ad.values+180)%360)-180; print('sideways turn given 1 5 25 50 75 95 99',T(np.quantile(s,[.01,.05,.25,.5,.75,.95,.99]),'%.0f'),'wrapped',(abs(di-q.ad)>180).mean())
for a0,a1 in ((-20,-8),(-4,4),(8,20)):
    print('bat points %d to %d: launch bin | n | given sideways 10 50 90 | actual less pointing 10 50 90 | place x'%(a0,a1))
    for l0,l1 in ((-60,-30),(-30,-15),(-15,-5),(-5,5),(5,15),(15,25),(25,35),(35,50),(50,65),(65,90)):
        k=q.ad.between(a0,a1)&q.laj.between(l0,l1); 
        if k.sum()>60: print('   %4d %5d | %s | %s | %.2f'%(l0,k.sum(),T(np.quantile(s[k],[.1,.5,.9]),'%.0f'),T(np.quantile((q.off0-q.ad)[k],[.1,.5,.9]),'%.0f'),np.median(xx[k])))
