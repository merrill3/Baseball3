import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v754/mechanism'); from sim import *
from scipy.optimize import brentq
print('MLB target                                     slope/mph same pitch: miss +1.27 foul -2.30 fair +1.03 | heart -6,0,+6: miss  9.2   ..  17.0  foul 61.9   ..  32.4  fair 28.9   ..  50.7')
pm,pfo,pf,x0,pk0=outcome(); report('ours, port',pm,pfo,pf)
# --- H1 as written: spread of off tied to z (same draw rescaled; whole spread kept)
for a in (.1,.2,.3):
    f=np.exp(-a*z-a*a); off=d['mean']+(d['woff']-d['mean'])*f
    report('H1 as written: wide x e^(-%.1f z)'%a,*outcome(off=off,wide=d['wide']*f)[:3])
# --- H1 on the bell (hit.s x e^(-a z)), the only place a tie can change where a touched ball is met
for a in (.1,.2,.3,.5,.8):
    report('H1 on the bell: hit.s x e^(-%.1f z)'%a,*outcome(smul=np.exp(-a*z-a*a))[:3])
# --- R0 for the push: reach with tm at the best time, by type
O_at=O['at']; near0=np.abs(d['tm']-O_at)<1.0; R0=np.zeros(N)
for ty in range(3):
    j=(t_==ty); q=np.percentile(d['reach'][j&near0],[5,50,95]); R0[j]=np.percentile(d['reach'][j&near0],99); print('   reach at the best time, type',ty,'p5 %.3f p50 %.3f p95 %.3f ; tune says %.3f'%(*q,SW['radius']*list(T['TYPEreach'].values())[ty]))
R0=np.maximum(R0,d['reach'])
def reach_push(pnew,scale=1.0):
    with np.errstate(all='ignore'): return np.where(fb,R0*(np.minimum(1,d['reach']/R0))**(np.exp(scale*U['late'][0]*pnew-U['late'][0]*d['push'])),d['reach'])
own=lambda c,fl=-99,top=U['top']: np.clip(E*(SW['batSd']*z)+c,fl,top)
def centre(fn):  # the constant that keeps fastballs' overall miss share
    base=pm[fb].mean(); g=lambda c: outcome(reach=reach_push(fn(c)))[0][fb].mean()-base
    return brentq(g,-6,8,xtol=.01)
print('   check: the push put back as recorded ->',end=' '); report('',*outcome(reach=reach_push(d['push']))[:3])
V={}
for nm,fl,sc in (('H2: push = own effort (no floor)',-99,1.0),('H2: own effort, floor -2',-2,1.0),('H2: own effort, floor 0',0,1.0),('H2: own effort, floor -2, rate x.6',-2,.6),('H2: own effort, floor 0, rate x.6',0,.6),('H2: own effort, floor -4, rate x.5',-4,.5)):
    def fn(c,fl=fl): return own(c,fl)
    def g(c,sc=sc,fn=fn): return outcome(reach=reach_push(fn(c),sc))[0][fb].mean()-pm[fb].mean()
    c=brentq(g,-12,14,xtol=.01); V[nm]=reach_push(fn(c),sc); report(nm+' (c %+.1f)'%c,*outcome(reach=V[nm])[:3])
# --- H3: the glance's curve steeper, glance share of touched fastballs held
K0=H['keep']; tf=fb&touched; base_g=(1-pk0[tf]).mean()
def Ksteep(mp):
    g=lambda c: (1-keep(x0[tf],[K0[0],K0[1]*c,K0[2]*mp,K0[3]*c,K0[4]*mp])).mean()-base_g
    c=brentq(g,.3,3); return [K0[0],K0[1]*c,K0[2]*mp,K0[3]*c,K0[4]*mp]
KS={mp:Ksteep(mp) for mp in (1.5,2,3)}
for mp in KS: report('H3 alone: powers x%.1f (widths x%.2f)'%(mp,KS[mp][1]/K0[1]),*outcome(K=KS[mp])[:3])
# --- together
for a in (.2,.3,.5):
    for mp in (1,2,3):
        report('H1 bell %.1f + H3 x%.0f'%(a,mp),*outcome(smul=np.exp(-a*z-a*a),K=KS.get(mp))[:3])
h2='H2: own effort, floor -2, rate x.6'
for a in (.3,.5):
    for mp in (1,2):
        report('H2 (floor -2, x.6) + H1 bell %.1f + H3 x%.0f'%(a,mp),*outcome(reach=V[h2],smul=np.exp(-a*z-a*a),K=KS.get(mp))[:3])
# --- others: the glance chance reads the swing's speed draw directly (log-odds of staying fair + g z)
for g_ in (.15,.3,.45): report('glance reads speed: log-odds keep + %.2f z'%g_,*outcome(gshift=g_*z)[:3])
for g_ in (.3,.45): report('H2 (floor -2, x.6) + glance reads speed %.2f z'%g_,*outcome(reach=V[h2],gshift=g_*z)[:3])
np.save(S+'/reachH2.npy',V[h2])
