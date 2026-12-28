# 7b2h7: the ruler's controls on the candidate (made worlds, written down as Savant does); what the candidate's feet and seconds are worth in catches by MLB's own chance (612's model, balls away from the wall); balls off the wall on the played seasons.   python3 -W ignore hands7.py
from lib7 import *; from cand import CAND
o=fl(CAND); al=D.y>0; aS=S.y>0; global_=None
for n,mul in (('ours against ours (must be 0)',{}),('a world with 1 % more drag (true: the change itself)',{'BALL.drag':1.01}),('a world with 5 % more lift',{'BALL.lift':1.05})):
    a=fly(draws(D,302),'k1',levers=CAND,mul=mul,parks=1); b=fly(draws(S,613),'k2',levers=CAND,mul=mul,parks=1); B,Bs,tB=np.round(a.r),np.round(b.r),np.round(b.t+.42,1)-.42
    print(n,'\n   read: feet',T(feet(o[0],al,B),'%+5.1f'),'| secs',T(secs(o[1],aS,Bs,tB),'%+6.3f'),'| sides',T(five(o[0],al,B),'%+5.1f'))
    if mul: x=fl(CAND,mul); print('   true: feet',T([np.nanmean((o[0].r-x[0].r)[(D.la0>=a_)&(D.la0<a_+5)]) for a_ in LB],'%+5.1f'),'| secs, like distance',T([np.nanmean((o[1].t-x[1].t-SL*(o[1].r-x[1].r))[S.has&(S.la0>=a_)&(S.la0<a_+5)]) for a_ in LB],'%+6.3f'))
sys.path.insert(0,HERE); import clock612 as K; d=K.d; w=draws(d,612); P=lambda r,t:(lambda q:K.mc.predict_proba(np.c_[q[0],q[1],t])[:,1])(K.togo(r,d.f)); p0=P(d.dist.values,K.tf); M_=d.t.values
print('\ncatches of 100 chances our flight gives against MLB\'s own balls: feet, seconds, both')
for n,l in (('today',{}),('candidate',CAND)):
    q=fly(w,'k3',levers=l,parks=1); s=d.la0.astype(int)//3; gr=(q.r-d.dist).clip(-90,90).groupby(s).mean(); gt=(q.t-M_).clip(-1,1).groupby(s).mean(); a,b=s.map(gr).values,s.map(gt).values
    for m_,k in (('14 to 28',d.la0.between(14,27)),('28 to 50',d.la0.between(28,50))): print('  %-10s %s'%(n,m_),' '.join('%+.1f'%(100*(x-p0)[k].mean()) for x in (P(d.dist.values+a,K.tf),P(d.dist.values,K.tf+b),P(d.dist.values+a,K.tf+b))))
FC='ev la sp pull L aa spinZ cutZ dragZ airZ park hit foul p hr hrh r pd t wall wallh fair half _'.split()
print('\nplayed: balls off the wall in the air of 1,000 in play, and hits of 100 of them')
for a in ('g8','c0','c1'):
    f=pd.concat([pd.DataFrame(np.fromfile('/root/w/r70/%s-%d.fly'%(a,s),'f4').reshape(-1,24).astype(float),columns=FC) for s in (108,109,110,111)]); f=f[(f.foul==0)&(f.park!=14)&(f.hr==0)]; k=f.wall>0; print('  %s %.2f, %.1f'%(a,1000*k.mean(),100*f.hit[k].mean()), 'height on it, ft',T(f.wallh[k].quantile([.1,.5,.9]),'%.1f'))
