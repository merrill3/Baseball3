# 612, 2: 515's time gate (within .05 s, every 5 degrees 15 to 60, at like distance) with our catches read 5 ft up, as then, and at the ground; by year; its reading by sides. today: js/ as it is (515's flight); g4's ball beside it.   python3 -W ignore gate612.py
from clock612 import *
TOD={'BALL.low':None,'BALL.share':0,'BALL.dragSd':.055,'BALL.bend.sd':2.5,'BALL.drag':.001522}; SL=np.interp(d.la0,[12,16,20,24,28,32.5,37.5,42.5],[.0106,.0128,.0145,.0154,.008,.0018,.0012,.0007]); has=m.attack_angle.between(-30,50).values; out=d.out.values==1; Y={'2024':d.y==2024,'2025':d.y==2025,'2026':d.y==2026,'all':d.y>0}; B=range(15,60,5)
for n_,l in (('today',TOD),('g4',{})):
    o=fly(draws(d,612),'g6',levers=l,parks=1)
    for k,R,T_ in (('5 ft (as 515)',np.where(out,o.r5,o.r),np.where(out,o.t5,o.t)),('ground',o.r.values,o.t.values)):
        z=T_-(d.t.values-SL*(d.dist.values-R)); raw=T_-d.t.values; av=lambda v,k_:np.nanmean(np.clip(v[k_],-1,1))
        for y,s in Y.items():
            c=[av(z,(has&s&(d.la0>=a)&(d.la0<a+5)).values) for a in B]; print('%-6s %-14s %-5s'%(n_,k,y),'like distance',T(c,'%+6.3f'),'out %d of 9'%sum(abs(x)>.05 for x in c),'| as it falls',T([av(raw,(has&s&(d.la0>=a)&(d.la0<a+5)).values) for a in B],'%+6.3f'))
        print('       sides, other line to pull line, launch 20 to 40',T([av(z,(has&(d.p>=u)&(d.p<v)&d.la0.between(20,39)).values) for u,v in ((-46,-30),(-30,-15),(-15,15),(15,30),(30,46))],'%+6.3f'))
print('balls by cell',[int((has&(d.la0>=a)&(d.la0<a+5)).sum()) for a in B],'caught of 100',[round(100*d.out[(d.la0>=a)&(d.la0<a+5)].mean()) for a in B])
print('\na harder control for A: drops kept on the list only as they were catchable (kept in proportion to the chance, none under .03), two worlds')
for s in (0,1):
    o,r,t,c=world(s); g,b=togo(r,d.f); ch=mc.predict_proba(np.c_[g,b,t])[:,1]; w=np.where(c==1,1,(np.random.default_rng(90+s).random(n)<np.where(ch<.03,0,np.minimum(1,ch*1.5)))*1)
    for k,x in (('ground',t),('5 ft',np.where(c==1,o.t5.fillna(3),t))): print('  world %d %-7s'%(s,k),T(run(rd(x),r,c,w)[:,0],'%+6.3f'),'drops kept %.2f'%w[c==0].mean())
