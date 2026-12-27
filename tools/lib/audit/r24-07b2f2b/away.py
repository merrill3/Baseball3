# 7b2f2b, cause 1 on Savant's estimates: what the angle is worth beside its rivals, at second, third and home. Chance taken = logistic(a + b x Savant's own logit + the terms), plays with an estimate of 3 to 97 of 100, each weighted as in savant.py; coefficients with errors by resampling games' days; then the excess by angle for each base; then the seconds.   python3 -W ignore away.py
from lib import *; E=pd.read_pickle('/root/w/brall.pkl'); inv=lambda r,res:np.select([res=='Safe',res=='Hold',res=='Out'],[1-r/.25,-r/.25,(-r-.75)/.25]); E['pr']=inv(E.rr,E.res); E['pf']=inv(-E.fr,E.res); E['pp']=((E.pr+E.pf)/2).clip(.002,.998); E['tr']=E.res!='Hold'
BS=[-9,.02,.1,.3,.5,.7,.9,.98,9]; B=pd.read_pickle('/root/w/b.pkl'); B=B[B.h.between(1,3)&(B.pos>=7)&~B.dgr].copy(); B1=pd.concat(pd.read_csv(f,usecols=['game_pk','at_bat_number','on_1b'],low_memory=False) for f in __import__('glob').glob('/root/w/bip/bip-*.csv')).drop_duplicates(['game_pk','at_bat_number']) if not os.path.exists('/root/w/on1.pkl') else pd.read_pickle('/root/w/on1.pkl'); B1.to_pickle('/root/w/on1.pkl')
B['g']=B.game_pk; B['n']=B['ab']-B.game_pk*1000; B=B.merge(B1.rename(columns={'on_1b':'r1','at_bat_number':'n'}),on=['game_pk','n'],how='left')
P=pd.concat([load(),load('ih','hh')]); P=P[P.h>0].drop_duplicates('ab').set_index('ab'); bs={2:(0,127.28),3:(-63.64,63.64),4:(0,0)}
def angto(b,x,y,sx,sy): gx,gy=x-sx,y-sy; hx,hy=bs[b][0]-x,bs[b][1]-y; return np.degrees(np.arccos(np.clip((gx*hx+gy*hy)/np.hypot(gx,gy)/np.hypot(hx,hy),-1,1)))
def join(sit,b):   # the page's plays of one kind beside their balls
    e=E[E.sit.str.startswith(sit)].copy(); e['up']=e.res=='Safe'
    if b==2: q=B.assign(up=B.h>1)
    elif b==3: q=B[B.h>1].assign(up=lambda d:d.h==3)
    else: q=B[(B.h==2)&B.r1.notna()].assign(up=lambda d:d.post_bat_score-d.bat_score-d.on_2b.notna()-d.on_3b.notna()>0); q['batter']=q.r1.astype(int)
    K=['game_date','batter','up']; one=lambda d:d[d.groupby(K).batter.transform('size')==1]; j=one(e).merge(one(q),on=K); k=lambda d:[d.res,pd.cut(d.pp,BS,labels=False)]; j['w']=(e.groupby(k(e)).size()/j.groupby(k(j)).size()).reindex(pd.MultiIndex.from_arrays(k(j))).values
    j=j.merge(P[['q_x','q_yy','q_sx','q_sy','q_d2','q_out','q_wall','q_ang','q_vball','q_turn','q_m2']],left_on='ab',right_index=True); j['A']=angto(b,j.q_x,j.q_yy,j.q_sx,j.q_sy); return j,e
def fit(X,x,w,it=40):
    b=np.zeros(X.shape[1])
    for _ in range(it): p=1/(1+np.exp(-np.clip(X@b,-30,30))); W=w*p*(1-p)+1e-9; b=b+np.linalg.solve((X*W[:,None]).T@X+1e-6*np.eye(X.shape[1]),X.T@(w*(x-p)))
    return b
lg=lambda p:np.log(p/(1-p)); Ro=np.random.default_rng(1)
for sit,b,t in (('Batter 1B, Going for 2B',2,'second, the batter'),('Batter 2B, Going for 3B',3,'third, the batter'),('Runner 1B, Hold 3B / Go HP',4,'home, the runner from first on a double')):
    j,e=join(sit,b); print('\n== %s: page %d, joined %d; excess (tried less estimate) by angle of his run to that throw, estimates 10 to 90: low | 14 to 28'%(t,len(e),len(j))); z=j.pp.between(.1,.9)
    f=lambda d:'%3.0f>%3.0f %+4.0f (%.0f) %4d'%(100*np.average(d.pp,weights=d.w),100*np.average(d.tr,weights=d.w),100*np.average(d.tr*1.-d.pp,weights=d.w),100*(d.tr*1.-d.pp).std()/len(d)**.5,len(d)) if len(d)>=15 else '  .                  '
    for u,w in ((0,50),(50,70),(70,90),(90,105),(105,120),(120,181)): d=j[z&j.A.between(u,w)]; print('%3d-%3d '%(u,w),' | '.join(f(x) for x in (d[d.la<14],d[(d.la>=14)&(d.la<28)])))
    m=j[j.pp.between(.03,.97)].dropna(subset=['w','ev','A','pp','q_out']).copy(); T={'one':np.ones(len(m)),'Savant logit':lg(m.pp),'angle, 60 to 120 as 0 to 1':np.clip((m.A-60)/60,0,1),'by a line (38 up)':(m.p.abs()>=38)*1.,'low ball':(m.la<14)*1.,'low and by a line':((m.la<14)&(m.p.abs()>=38))*1.,'at the wall':((m.q_wall>0)|(m.q_out>340))*1.,'exit speed, 10 mph':(m.ev-95)/10,'100 ft farther from the base':np.hypot(m.q_x-bs[b][0],m.q_yy-bs[b][1])/100-2,'left field':(m.p<0)*1.,'pulled':((m.p<0)==m.R)*1.}
    X=np.c_[tuple(np.asarray(v,float) for v in T.values())]; x=m.tr.values*1.; w=m.w.values; c=fit(X,x,w); S=np.array([fit(X[i],x[i],w[i],15) for i in (Ro.integers(0,len(m),len(m)) for _ in range(60))]).std(0); print('   n %d: '%len(m)+'; '.join('%s %.2f (%.2f)'%(k,v,s) for k,v,s in zip(T,c,S)))
    if b==2: j.to_pickle('/root/w/j2.pkl')
# seconds: how much Savant's own logit moves for a runner's speed on the same ball (his speed in, an average fielder: pf; an average runner: pr)
j=pd.read_pickle('/root/w/j2.pkl'); m=j[j.pr.between(.05,.95)&j.pf.between(.05,.95)&j.v.notna()]; y=lg(m.pf)-lg(m.pr); s,i=np.polyfit(m.v,y,1); print('\nSavant\'s logit for one ft/s of the batter\'s speed, same ball: %.3f (n %d); by estimate %s'%(s,len(m),' '.join('%.2f'%np.polyfit(q.v,lg(q.pf)-lg(q.pr),1)[0] for q in (m[m.pp<.4],m[m.pp>=.4]))))
print('a ft/s is worth .25 s home to second (ours and by 180 ft at speed), .13 s over the last 95 ft: so a second is worth %.1f to %.1f of logit'%(s/.25,s/.13))
