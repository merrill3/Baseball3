# 7b2g4f part 1: hard air fouls by the bat's direction.   python3 -I -B -W ignore part1.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib750 import *
m,o=full(M()),full(U()); E=np.arange(-20,31,5); LB=['<-20']+['%d'%a for a in E[:-1]]+['30+']; GM=sum(json.load(open(O+'joined3-%d.json'%s))['games'] for s in SEEDS)
C=json.load(open(HE+'/../r24-07b2pt1/arms/joined3.json'))['SWING.steer']
def rule(q,K=20,seed=750): # the engine's SWING.steer, habit 0 and control 1: where the ball is when it comes down; foul past 45
    r=np.random.default_rng(seed); u=np.clip(q.u.values,-70,70); la=q.la0.values; so=lambda x:3*np.log1p(np.exp(x/3)); t=np.clip(-u,0,40)/20; k=u*u/1600; lost=(1-q.ev/(1.23*q.bs+.2116*q.mph)).clip(0,.7).values
    mid=C['A']+C['bat']*q.ad.values+C['inside']*q.ins.values-C['topped']*u-(C['under']-C['topped'])*so(u); sd=np.exp(C['sd']+C['lost']*lost+C['turned']*k/(1+k)); air=1/(1+np.exp((10-la)/2)); Y=C['stray']; st=1/(1+np.exp(-(Y['at']+Y['turned']*t+Y['lost']*lost))); F=C['field']; out=np.zeros(len(q))
    left=np.where(q.R,-.5,.5)*((1-air)*C['left'][0]+air*C['left'][1]); kn=(1-air)[:,None]*np.array(C['ground'])+air[:,None]*np.array(C['air'])
    for _ in range(K):
        y=mid+sd*r.normal(size=len(q)); p=np.zeros(len(q)); lo=y<=kn[:,0]; hi=y>=kn[:,-1]; i=np.clip((kn<y[:,None]).sum(1),1,10); j=np.arange(len(q)); a,b=kn[j,i-1],kn[j,i]; F_=np.array(F); p=F_[i-1]+(F_[i]-F_[i-1])*(y-a)/(b-a); p=np.where(lo,F[0]+y-kn[:,0],np.where(hi,F[-1]+y-kn[:,-1],p))+left
        s=r.random(len(q))<st; p=np.where(s,r.normal(Y['mid'],Y['sd'],len(q)),p); out+=np.abs(p)>45
    return 100*out/K
o['bwd']=False; L=np.fromfile(W+'/u749.f32','f4').reshape(-1,3,len(ours3()))[0][0]; a=ours3(); o['la1']=pd.Series(L[(~a.high).values]).values if len(o)==int((~a.high).sum()) else np.nan; o['bwd']=o.la1.abs()>90
o['caught']=o.route==7; o['foul']=~o.fair|o.caught; m['foul']=~m.fair
def row(q,mlb_,f): return [ce(100.*f[q.s==i],q.cl[q.s==i],mlb_) for i in range(len(E)+1)]
def show(t,r): print('   %-34s'%t,' '.join('%5.1f(%.1f)%s'%(a,e,'T' if n<MIN else '') if n>1 else '   -    ' for a,e,n in r))
for bx,lo,hi,a,b in (('95 up, 25 up',95,999,25,91),('85 to 95, 10 to 25',85,95,10,25)):
    print('\n=== %s. Steps of direction (pull +):'%bx,' '.join(LB)); q=m[(m.ev>=lo)&(m.ev<hi)&(m.la>=a)&(m.la<b)].copy(); q['s']=np.digitize(q.ad,E); R=row(q,True,q.foul); print('   MLB n',[x[2] for x in R]); show('MLB foul of 100',R)
    for y in (2024,2025,2026): g=q[q.y==y]; show('  %d'%y,row(g,True,g.foul))
    v,e,n=ce(100.*q.foul,q.cl,True); print('   MLB whole: foul %.1f (%.1f), n %d; years %s'%(v,e,n,T([100*q.foul[q.y==y].mean() for y in (2024,2025,2026)]))); mf=np.array([x[0] for x in R])
    for k,nm in (('ev','losses paid'),('evw','as written')):
        q=o[(o[k]>=lo)&(o[k]<hi)&(o.la>=a)&(o.la<b)].copy(); q['s']=np.digitize(q.ad,E); print(' ours,',nm,'n',[int((q.s==i).sum()) for i in range(len(E)+1)],'whole',len(q))
        show('glanced',row(q,False,q.gl)); show('by the lines',row(q,False,q.foul&~q.gl)); show('fair',row(q,False,~q.foul)); show('foul in all',row(q,False,q.foul)); g=q[~q.gl]; Rl=row(g,False,g.foul); show('lines, of unglanced balls only',Rl)
        w=lambda f:'%.1f (%.1f)'%ce(100.*f,q.cl,False)[:2]; print('   whole: foul',w(q.foul),'| glanced',w(q.gl),'of them off backward',int((q.gl&q.bwd).sum()),'| lines',w(q.foul&~q.gl),'| foul, caught fouls as in play',w(~q.fair),'| of the fouls, glanced %.1f'%(100*q.gl.sum()/q.foul.sum()),'| of fouls in the middle 15 degrees: %.1f'%(100*(q.foul&q.s.between(4,6)).sum()/q.foul.sum()))
        q['lost']=(1-q.ev/(1.23*q.bs+.2116*q.mph)).clip(0,.7); rf=pd.Series(rule(q),q.index); g=q[~q.gl]; show('(A) the rule on unglanced: foul',[ce(rf[g.index][g.s==i],g.cl[g.s==i],False) for i in range(len(E)+1)]); print('       whole: rule %.1f, real %.1f'%(rf[g.index].mean(),100*g.foul.mean()))
        g=q[q.gl]; show('(A) the rule on glanced: foul',[ce(rf[g.index][g.s==i],g.cl[g.s==i],False) for i in range(len(E)+1)]); lf=np.array([x[0] for x in Rl]); real=100.*q.foul; cor=(lf/np.maximum(np.array([rf[q[~q.gl&(q.s==i)].index].mean() for i in range(len(E)+1)]),.01))
        for t,f in (('A the engine\'s rule',rf),('A scaled to the real lines by step',pd.Series((rf*cor[q.s.values]).clip(0,100),q.index)),('B our lines by step',pd.Series(lf[q.s.values],q.index)),('C MLB by step',pd.Series(mf[q.s.values],q.index))):
            h=real.where(~q.gl,f); show('put back, '+t[:22],[ce(h[q.s==i],q.cl[q.s==i],False) for i in range(len(E)+1)]); v,e,n=ce(h,q.cl,False); print('       %s: whole foul %.1f (%.1f); glanced balls go foul %.1f'%(t,v,e,f[q.gl].mean()))
    print('   share of balls by step: MLB',T(100*np.bincount(np.digitize(m.ad[(m.ev>=lo)&(m.ev<hi)&(m.la>=a)&(m.la<b)],E),minlength=12)/max(1,((m.ev>=lo)&(m.ev<hi)&(m.la>=a)&(m.la<b)).sum())),'| ours (paid)',T(100*np.bincount(np.digitize(o.ad[(o.ev>=lo)&(o.ev<hi)&(o.la>=a)&(o.la<b)],E),minlength=12)/((o.ev>=lo)&(o.ev<hi)&(o.la>=a)&(o.la<b)).sum()))
    q=m[(m.ev>=lo)&(m.ev<hi)&(m.la>=a)&(m.la<b)]; i=np.digitize(o.ad,E); sel=(o.ev>=lo)&(o.ev<hi)&(o.la>=a)&(o.la<b); mw=np.bincount(np.digitize(q.ad,E),minlength=12)/len(q); ow=np.bincount(i[sel],minlength=12)/sel.sum(); print('   MLB\'s foul shares on our mix of directions: %.1f; on its own %.1f'%((mf*ow).sum(),(mf*mw).sum()))
