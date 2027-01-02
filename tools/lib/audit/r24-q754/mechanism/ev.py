import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v754/mechanism'); from sim import *
RH=np.load(S+'/RH.npy'); K0=H['keep']
gs=np.where(np.isfinite(d['gs']),d['gs'],np.log((1-rng.random(N))*(1-rng.random(N)))); ne=rng.normal(0,SW['evSd'],N)
def wq(v,w,qs):
    o=np.argsort(v); v=v[o]; c=np.cumsum(w[o]); c/=c[-1]; return [v[np.searchsorted(c,q)] for q in qs]
def run(nm,c=0.,smul=1.,K=None,gsh=None,h4=False,reach=None):
    reach_=d['reach'] if reach is None else reach
    miss=(np.abs(d['tm'])>SW['missMs'])|(np.abs(d['woff'])>reach_)
    x,q=place(d['woff'],d['mean'],d['wide'],reach_,more+c*z,wider,d['usual'],aim,d['lk'],d['csd'],smul)
    pk=keep(x,K)
    if gsh is not None: pk=1/(1+np.exp(-(np.log(pk/(1-pk))+gsh)))
    ph=physics(d,x,spot,end,gs,ne); back=np.abs(ph['mla'])>=90; pkb=np.where(back,0,pk)  # a ball that leaves backward is a foul at the bare speed
    evp=np.maximum(20,ph['ev']); evg=np.maximum(20,ph['ev'] if h4 else ph['mev']); pfa=pkb*pfair(d['dep'],x)
    most=1.23*d['bs']+.2116*d['mph']
    out=[]
    for lab,sel in (('steps -3..-1',(k>=-3)&(k<=-1)),('steps +1..+3',(k>=1)&(k<=3)),('all steps',np.abs(k)<=10)):
        i=heart&touched&~miss&sel&np.isfinite(ph['ev'])   # swings touched in the record and still touched (their climb is known)
        v=np.concatenate([evp[i],evg[i]]); w=np.concatenate([pkb[i],1-pkb[i]]); qa=wq(v,w,[.25,.5,.75,.9])
        squ=(np.concatenate([evp[i]>=.8*most[i],evg[i]>=.8*most[i]])*w).sum()/w.sum()
        fo=np.concatenate([pkb[i]-pfa[i],1-pkb[i]]); sqf=(np.concatenate([evp[i]>=.8*most[i],evg[i]>=.8*most[i]])*fo).sum()/fo.sum(); fm=wq(v,fo,[.5])[0]
        qf=wq(evp[i],pfa[i],[.5,.9]); laf=wq(np.clip(ph['mla'][i],-89,89),pfa[i],[.25,.5,.75])
        hardair=(pfa[i]*((evp[i]>=95)&(ph['mla'][i]>=20)&(ph['mla'][i]<=40))).sum()/i.sum()*100
        out.append('   %-12s all contact p25 %.1f p50 %.1f p75 %.1f p90 %.1f sq-up %.1f | fouls: median %.1f sq-up %.1f | fair: p50 %.1f p90 %.1f, launch p25 %.0f p50 %.0f p75 %.0f ; fair 95+ at 20-40 deg of 100 touched %.2f'%(lab,*qa,100*squ,fm,100*sqf,*qf,*laf,hardair))
    print(nm); print('\n'.join(out))
print('fastballs in the heart, under two strikes; swings touched in the record (H1 on the bell and a tie on the middle leave who misses alone)')
run('ours, port')
run('H1 on the bell .3',smul=np.exp(-.3*z-.09)); run('H1 on the bell .5',smul=np.exp(-.5*z-.25))
run('one narrower bell for all (x.7)',smul=.7); run('one wider bell for all (x1.4)',smul=1.4)
from scipy.optimize import brentq
tf=fb&touched; x0=outcome()[3]; base_g=(1-keep(x0[tf])).mean()
def Ksteep(mp):
    c=brentq(lambda c:(1-keep(x0[tf],[K0[0],K0[1]*c,K0[2]*mp,K0[3]*c,K0[4]*mp])).mean()-base_g,.3,3); return [K0[0],K0[1]*c,K0[2]*mp,K0[3]*c,K0[4]*mp]
run('H3 alone: powers x2',K=Ksteep(2)); run('H1 bell .3 + H3 x2',smul=np.exp(-.3*z-.09),K=Ksteep(2)); run('H1 bell .3 + H3 x2 + H4',smul=np.exp(-.3*z-.09),K=Ksteep(2),h4=True)
run('H4 alone (a glanced foul pays the losses)',h4=True)
run('middle tied .9 in a unit z',c=.9); run('middle tied .9 + H4',c=.9,h4=True)
run('glance reads speed .45 z',gsh=.45*z)
