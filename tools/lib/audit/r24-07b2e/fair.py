# Part 1.17: who goes foul under each rule: fair of 100 touched, by launch and by where the pitch was; MLB seen, MLB told, and ours told.   python3 fair.py NAME ..
import sys; names=sys.argv[1:]; mode='ours'
import subprocess,os
LB=[-90,-40,-25,-10,0,10,20,30,40,50,90]; ZB=[0,1.6,2.1,2.6,3.1,6]; VB=[0,60,70,75,80,85,90,95,100,105,130]
if os.environ.get('PART')=='mlb':
    sys.argv=['rule.py','x','mapev,tilt']; exec(open('rule.py').read().split("if __name__")[0]); N=lambda a:' '.join('%5.1f'%x for x in a)
    for t,q in (('24-25',m[m.y<2026]),('26   ',m[m.y==2026])):
        d=data(q); f=q.fair.values*1.; g=lambda v:N([100*f.mean()]+[100*f[(q.la>=a)&(q.la<b)].mean() for a,b in zip(LB,LB[1:])])+' | height '+N([100*f[(q.z>=a)&(q.z<b)].mean() for a,b in zip(ZB,ZB[1:])])+' | mph '+N([100*f[(q.ev>=a)&(q.ev<b)].mean() for a,b in zip(VB,VB[1:])])+' | mph, flies '+N([100*f[(q.la>=15)&(q.la<50)&(q.ev>=a)&(q.ev<b)].mean() for a,b in zip(VB,VB[1:])]); print('MLB',t,'seen       all, launch',g(0))
        for nm in names:
            R=json.load(open('/root/w/rule-%s.json'%nm)); X={**map7.P0,**R['X']}; mu,s,w=law(X,d); k=np.asarray(front(X,J.array(R['K']),d)); s2=J.exp(X['s2']); F=lambda e:np.asarray((1-w)*norm.cdf((back(X,d,0*mu+e)[0]-mu)/s)+w*norm.cdf((e-X['m2'])/s2)); f=(F(44.999)-F(-45))*k; print('MLB',t,'told %-6s                '%nm,g(0))
else:
    sys.argv=['tell.py']; from tell import *; N=lambda a:' '.join('%5.1f'%x for x in a); z=o.z.values; true=true
    q=our(*G4); al=len(q); g=lambda f:N([100*f.mean()*n/REP/al]+[100*f[(la>=a)&(la<b)].mean() for a,b in zip(LB,LB[1:])])+' | height '+N([100*f[(z>=a)&(z<b)].mean() for a,b in zip(ZB,ZB[1:])])+' | mph '+N([100*f[(ev>=a)&(ev<b)].mean() for a,b in zip(VB,VB[1:])])+' | mph, flies '+N([100*f[(la>=15)&(la<50)&(ev>=a)&(ev<b)].mean() for a,b in zip(VB,VB[1:])])
    print('ours (launch and height: of those with a direction) touched %d, with a direction %d'%(al,n/REP)); print('ours in play                    ',g((np.abs(old())<=45)*1.))
    for nm in names: print('ours told %-6s                '%nm,g((np.abs(new(nm))<=45)*1.))
    for t,q in (('MLB',have(big())),('ours',o)): u=q.la-q.aa; k=(q.la>=10)&(q.la<50); print(t,'launch 10-50: ad %.2f (%.2f) ins %.3f (%.3f) u %.2f (%.2f) z %.2f; all: ad %.2f (%.2f) ins %.3f u %.2f (%.2f) ev %.1f'%(q.ad[k].mean(),q.ad[k].std(),q.ins[k].mean(),q.ins[k].std(),u[k].mean(),u[k].std(),q.z[k].mean(),q.ad.mean(),q.ad.std(),q.ins.mean(),u.mean(),u.std(),q.ev.mean()))
