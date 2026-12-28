# 606, 2: 602's glove test without leaning on direction, on EVERY ball (stood.py's sample held only the drops Savant called catchable, picked by where they came down: void). Where outfielders usually stand for this hitter, side and park, from his other plays (five parts), says how likely the same ball in the same direction is to be caught.   python3 -W ignore stood2.py
from lib6 import *; src=open(HERE+'/stood.py').read(); exec(src[:src.index("k=['y','m'")].split('\n',1)[1].replace('from lib6 import *; ',''))
k=['y','m','who','side','evr','o']; b=b.reset_index(drop=True).reset_index(names='ib'); B_=pd.concat([pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=['game_pk','at_bat_number','batter','type']) for f in sorted(glob.glob('/root/w/bip/bip-*.csv'))]); B_=B_[B_.type=='X'].drop_duplicates(['game_pk','at_bat_number']); b=b.merge(B_[['game_pk','at_bat_number','batter']],on=['game_pk','at_bat_number'],how='left')
j=a[~a.duplicated(k,keep=False)].merge(b[~b.duplicated(k,keep=False)],on=k); j['r']=np.hypot(j.sx,j.sy); j['t']=np.degrees(np.arctan2(j.sx,j.sy)); print('plays that teach the spots',len(j),'balls',len(b))
b['f']=np.degrees(np.arctan2(b.hc_x-126,205-b.hc_y)); b=b[b.f.abs()<45].copy(); b['part']=np.random.default_rng(6).integers(0,5,len(b)); j=j.merge(b[['ib','part']],on='ib')
for v in ('r','t'):   # hitter, side; park, side; the league by side
    for p in (7,8,9):
        out=np.zeros(len(b))
        for q in range(5):
            t=j[(j.part!=q)&(j.pos==p)]; lg=t.groupby('side')[v].mean(); x=t[v]-t.side.map(lg); pk=x.groupby([t.home_team,t.side]).agg(['sum','size']); pk=pk['sum']/(pk['size']+20); x2=x-pd.Series(pk.reindex(pd.MultiIndex.from_frame(t[['home_team','side']])).values,t.index).fillna(0); hb=x2.groupby([t.batter,t.side]).agg(['sum','size']); hb=hb['sum']/(hb['size']+6); m=(b.part==q).values; z=b[m]; out[m]=z.side.map(lg).values+np.nan_to_num(pk.reindex(pd.MultiIndex.from_frame(z[['home_team','side']])).values)+np.nan_to_num(hb.reindex(pd.MultiIndex.from_frame(z[['batter','side']])).values)
        b['%s%d'%(v,p)]=out
print('spread of the usual spots at one side: depth, ft',[round(b.groupby('side')['r%d'%p].std().mean(),1) for p in (7,8,9)],'degrees',[round(b.groupby('side')['t%d'%p].std().mean(),1) for p in (7,8,9)])
d=pd.DataFrame(dict(ev0=b.launch_speed,la0=b.launch_angle.astype(float),p=b.f*np.where(b.side=='R',-1,1),L=(b.side=='L')*1.,aa=b.attack_angle.where(b.attack_angle.between(-30,50)).fillna(4+.3*b.launch_angle),elev=b.home_team.map(ELEV).astype(float),f=b.f,park=b.home_team,y=b.y,o=b.o,dist=b.hit_distance_sc,part=b.part,**{c:b[c] for c in ('r7','r8','r9','t7','t8','t9')})); d=d[(d.ev0>=70)&d.la0.between(12,42)].reset_index(drop=True)
near=lambda r:np.sort(np.c_[[np.hypot(d['r%d'%p]-r,np.radians(d['t%d'%p]-d.f)*r) for p in (7,8,9)]].T,1)[:,:1]
def gaps(r): D=np.c_[[np.hypot(d['r%d'%p]-r,np.radians(d['t%d'%p]-d.f)*r) for p in (7,8,9)]].T; i=D.argmin(1); u=np.arange(len(d)); return np.c_[D[u,i],np.c_[[d['r%d'%p]-r for p in (7,8,9)]].T[u,i],np.abs(np.c_[[np.radians(d['t%d'%p]-d.f)*r for p in (7,8,9)]].T[u,i])]
gp=d.part.values
def run(y,c,sel):
    X=np.c_[d.ev0,d.la0,d.aa,d.p,d.L]; e=np.zeros(len(d)); z=np.zeros(len(d))
    for q in range(5): t=gp!=q; e[~t]=G(max_iter=250,learning_rate=.07,min_samples_leaf=50).fit(X[t],y[t]).predict(X[~t])
    g=np.c_[gaps(e),d.la0,d.ev0]
    for q in range(5): t=gp!=q; z[~t]=K(max_iter=120,learning_rate=.07,min_samples_leaf=80).fit(g[t],c[t]).predict_proba(g[~t])[:,1]
    r=np.clip(y-e,-70,70); O=[]
    for l,u in sel:
        m=(d.la0.between(l,u)&(e>200)&(e<370)).values; D=lambda v:pd.get_dummies(pd.Series(v),dtype=float).values; W=np.c_[D((e[m]//8).astype(int)*2+d.L.values[m].astype(int)),D((d.f.values[m]//3).astype(int)*100+(e[m]//20).astype(int)),D((d.f.values[m]//3).astype(int)*2+d.L.values[m].astype(int)),D(d.park.values[m]),D(d.y.values[m]),d.la0.values[m],d.la0.values[m]**2,d.ev0.values[m],(d.ev0.values[m]-90)**2]; P=lambda v:v-W@np.linalg.lstsq(W,v,rcond=None)[0]; Y,E,Z=P(r[m]),P(c[m]*1.),P(z[m]); B=(Z@Y)/(Z@E); O.append((B,np.sqrt(((Z*(Y-B*E))**2).sum())/abs(Z@E),m.sum()))
    return O
S=((12,16),(17,21),(22,26),(27,32),(33,42),(12,26),(14,32)); mc=K(max_iter=200,min_samples_leaf=60).fit(np.c_[gaps(d.dist.values),d.la0,d.ev0],d.o); T3={'made, at the ground':[],'made, caught 2.5 ft up':[],'made, caught 5 ft up':[]}
for w in range(5):
    o=fly(draws(d,215+w),'st',parks=1).fillna(200); rng=np.random.default_rng(5+w); C=(rng.random(len(d))<mc.predict_proba(np.c_[gaps(o.r.values),d.la0,d.ev0])[:,1])*1
    for n,y in zip(T3,(o.r.values,np.where(C==1,(o.r+o.r5)/2,o.r),np.where(C==1,o.r5,o.r))): T3[n].append([v[0] for v in run(y,C,S)])
print('balls',len(d),'caught of 100',round(100*d.o.mean()),'\nfeet a catch takes off the distance by launch',S,'| five made worlds, mean (error)'); print('  true at 5 ft up        ',T([(o.r5-o.r)[(C==1)&d.la0.between(*s)].mean() for s in S],'%+6.1f'))
for n,v in T3.items(): v=np.array(v); print('  %-22s'%n,' '.join('%+6.1f (%.1f)'%z for z in zip(v.mean(0),v.std(0,ddof=1)/np.sqrt(5))))
g0,g5=[np.array(T3[n]).mean(0) for n in ('made, at the ground','made, caught 5 ft up')]; v=run(d.dist.values.astype(float),d.o.values,S); print('  %-22s'%'MLB',' '.join('%+6.1f (%.1f)'%z[:2] for z in v)); print('  the height it was read at, ft (error)',' '.join('%5.1f (%.1f)'%(5*(z[0]-a_)/(b_-a_),abs(5*z[1]/(b_-a_))) for z,a_,b_ in zip(v,g0,g5)))
