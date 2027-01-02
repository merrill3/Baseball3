import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v754/mechanism'); from sim import *
tf=fb&touched; B=H['broad']
mm=H['c1']*(d['usual']+aim)+more-B[1]; ss=H['s']*wider*B[0]*d['lk']/T['BAT']['launchK']
print('touched fastballs: the bell\'s middle m (inches, + = bat over): p10 %.2f p50 %.2f p90 %.2f ; its spread s: p10 %.2f p50 %.2f p90 %.2f ; cut at +-%.1f ; keep half-widths under %.2f, topped %.2f'%(*np.percentile(mm[tf],[10,50,90]),*np.percentile(ss[tf],[10,50,90]),H['R'],H['keep'][1],H['keep'][3]))
xr=d['x'][tf]*H['R']; print('where touched fastballs are met (x*R inches, + = bat under): p5 %.2f p25 %.2f p50 %.2f p75 %.2f p95 %.2f ; share |xR|>2: %.3f'%(*np.percentile(xr,[5,25,50,75,95]),(np.abs(xr)>2).mean()))
print('one spread for all swings (x the bell), touched fastballs: glanced of touched | foul of touched | fair of touched')
for sm in (.25,.5,.7,1,1.4,2,4):
    pm,pfo,pf,x,pk=outcome(smul=sm); print('   x%.2f: glanced %.1f  foul %.1f  fair %.1f ; sd of x*R %.2f'%(sm,100*(1-pk[tf]).mean(),100*pfo[tf].mean(),100*pf[tf].mean(),(x[tf]*H['R']).std()))
# the middle: move every swing's middle by c inches, and scale m
print('the bell\'s middle moved (inches toward the bat being under the ball = -m):')
import lib
for c in (-1,-.5,0,.5,1):
    more0=more.copy(); 
    x,q=place(d['woff'],d['mean'],d['wide'],d['reach'],more+c,wider,d['usual'],aim,d['lk'],d['csd']); pk=keep(x); pf=pk*pfair(d['dep'],x)
    print('   middle %+.1f: glanced %.1f fair of touched %.1f'%(c,100*(1-pk[tf]).mean(),100*pf[tf].mean()))
# P(fair | not glanced) by place
xbin=np.clip(np.floor((d['x']+1)/.2),0,9).astype(int); ng=fb&(r>=2)
print('fair of 100 touched-not-glanced fastballs by x (10 steps from topped -1 to under +1):',' '.join('%.0f'%(100*(r[ng&(xbin==b)]>=6).mean()) for b in range(10)))
print('glanced of 100 touched by the same steps:',' '.join('%.0f'%(100*(r[tf&(xbin==b)]==1).mean()) for b in range(10)), '; share of touched in each:',' '.join('%.0f'%(100*(xbin[tf]==b).mean()) for b in range(10)))
