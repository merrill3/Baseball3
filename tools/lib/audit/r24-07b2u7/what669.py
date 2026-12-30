# 7b2u7: worked out, NOT an arm: what the rows of second would read over the levers, before any season is played (level, run and sd refitted each time to caught, the tries' gain and its spread). On 7b2u6's a1 chances.   python3 -u -W ignore what669.py DIR ARM SEED ..
import sys; from emu669 import *; from scipy.optimize import fsolve
D,arm=sys.argv[1:3]; S=[int(x) for x in sys.argv[3:]]; l=lev(arm); c=load(D,arm,S)[0]; c=c[c.base==1].reset_index(drop=True); print('MLB:',{k:'%.2f (%.2f)'%v for k,v in mlbcat(1).items()},'; third',{k:'%.2f (%.2f)'%v for k,v in mlbcat(2).items()})
print(' path after seen at | run level sd | caught gain sd | tenth, a foot at the catch, distance a tenth | slow less fast | at the catch | foot at release | outs by thirds of speed | tries x')
n0=None
for pa,af,se,at in [(90,.436,.001,1),(87.75,.436,.001,1),(87.75,.27,.001,1),(87.75,.22,.001,1),(87.75,.22,.3,1),(87.75,.22,.6,1),(87.75,.22,.8,1),(87.75,.22,.95,1),(87.75,.22,.8,.7),(87.75,.22,.8,.4),(87.75,.22,.8,0),(87.75,.18,.8,.7),(87.75,.26,.8,.7)]:
    l['path'],l['after'][0],l['seen'],l['at']=pa,af,se,at
    def f(x): l['run'][0],l['level'][0],l['sd']=x; e=emu(c,l,1); w=e['g0']*mult(l['when'],c,0); r=erows(c,e,w,1); f.k=e,w,r; return [(r['gain']-10.9)*.05,(r['out']-22.4)*.02,(r['sdg']-3.77)*.05]
    fsolve(f,[l['run'][0],l['level'][0],l['sd']],xtol=2e-3,maxfev=16); e,w,r=f.k; n0=n0 or w.sum(); i=np.digitize(c.v,[np.interp(q,np.cumsum(w[np.argsort(c.v.values)])/w.sum(),np.sort(c.v.values)) for q in (1/3,2/3)])
    print(' %.2f %.3f %.3f %.1f | %.3f %+.3f %.3f | %.1f %.1f %.2f | %.1f %.1f %+.2f | %+.2f | %.1f | %+.2f | %s | %.2f'%(pa,af,se,at,l['run'][0],l['level'][0],l['sd'],r['out'],r['gain'],r['sdg'],r['tenth'],r['foot2'],r['dpop'],r['slow'],r['d'],r['foot'],' '.join('%.1f'%(100*wm(e['pout'][i==k],w[i==k])) for k in range(3)),w.sum()/n0),flush=True)
