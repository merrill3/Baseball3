# 606, 2: 602's glove test again without leaning on direction: at one direction and one expected distance the same ball is caught or drops by where the outfielder STOOD that day (Savant's plays, start to 15 ft). Control: the same balls and the same men, flown by our flight, caught by how far the ball came down from him.   python3 -W ignore stood.py
from lib6 import *; import glob
from sklearn.ensemble import HistGradientBoostingRegressor as G, HistGradientBoostingClassifier as K
R=[]
for f in sorted(glob.glob('/root/w/oaa/*.json')):
    for r in json.load(open(f)):
        if r['intercept_fielder_role_pos'] in (7,8,9): R.append((int(r['year']),int(r['api_game_date_month_mm']),int(r['target_mlb_id']),r['resp_bat_side'],int(float(r['h_launch_speed'] or 0)),r['intercept_fielder_role_pos'],r['intercept_fielder_starting_position_x'],r['intercept_fielder_starting_position_y'],r['intercept_point_x'],r['intercept_point_y'],int(str(r['is_hit_into_play_field_out'])=='1')))
a=pd.DataFrame(R,columns='y m who side evr pos sx sy ix iy o'.split()).dropna(); L=[]
for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
    d=pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols='game_pk at_bat_number game_date game_type events type stand home_team launch_speed launch_angle attack_angle hc_x hc_y hit_distance_sc hit_location des fielder_7 fielder_8 fielder_9'.split()); L.append(d[(d.type=='X')&(d.game_type=='R')&d.hit_location.isin([7,8,9])&d.launch_speed.notna()&d.launch_angle.between(10,45)&(d.events!='home_run')&d.hit_distance_sc.notna()])
b=pd.concat(L).drop_duplicates(['game_pk','at_bat_number']); b=b[(b.home_team!='COL')&~b.des.fillna('').str.contains('wall')]; b['who']=np.select([b.hit_location==k for k in (7,8,9)],[b['fielder_%d'%k] for k in (7,8,9)]).astype(int); b['y']=b.game_date.str[:4].astype(int); b['m']=b.game_date.str[5:7].astype(int); b['evr']=np.floor(b.launch_speed+.5).astype(int); b['side']=b.stand; b['o']=b.events.isin(['field_out','sac_fly','double_play','sac_fly_double_play'])*1
k=['y','m','who','side','evr','o']; j=a.reset_index(drop=True).reset_index(names='ia').merge(b.reset_index(drop=True).reset_index(names='ib'),on=k); X_=2.375*(j.hc_x-126); Y_=2.375*(205-j.hc_y); j['mm']=np.hypot(j.ix-X_-np.nanmedian(j.ix-X_),j.iy-Y_-np.nanmedian(j.iy-Y_)); j=j[j.mm<22].sort_values('mm'); j=j[~j.ia.duplicated()&~j.ib.duplicated()]   # the same key twice: told apart by the marked spot (a 15 ft grid)
j['f']=np.degrees(np.arctan2(j.hc_x-126,205-j.hc_y)); j=j[j.f.abs()<45].reset_index(drop=True); print('plays matched',len(j),'caught of 100',round(100*j.o.mean()))
d=pd.DataFrame(dict(ev0=j.launch_speed,la0=j.launch_angle.astype(float),p=j.f*np.where(j.side=='R',-1,1),L=(j.side=='L')*1.,aa=j.attack_angle.where(j.attack_angle.between(-30,50)).fillna(4+.3*j.launch_angle),elev=j.home_team.map(ELEV).astype(float),f=j.f,sx=j.sx.astype(float),sy=j.sy.astype(float),park=j.home_team,y=j.y,pos=j.pos,o=j.o,dist=j.hit_distance_sc)); d=d[d.ev0>=70].reset_index(drop=True); o=fly(draws(d,15),'st',parks=1); ok=o.r.notna(); d,o=d[ok].reset_index(drop=True),o[ok].reset_index(drop=True)
rad=np.radians(d.f.values); gp=np.random.default_rng(6).integers(0,5,len(d))
gap=lambda r:np.c_[np.hypot(d.sx,d.sy)-r, np.abs(np.degrees(np.arctan2(d.sx,d.sy))-d.f)*np.pi/180*r]
def run(y,c,sel,direct=True):
    X=np.c_[d.ev0,d.la0,d.aa,d.p,d.L]; e=np.zeros(len(d)); z=np.zeros(len(d))
    for q in range(5): t=gp!=q; e[~t]=G(max_iter=250,learning_rate=.07,min_samples_leaf=50).fit(X[t],y[t]).predict(X[~t])
    g=np.c_[gap(e),d.la0,d.ev0]
    for q in range(5): t=gp!=q; z[~t]=K(max_iter=120,learning_rate=.07,min_samples_leaf=80).fit(g[t],c[t]).predict_proba(g[~t])[:,1]
    r=np.clip(y-e,-70,70); O=[]
    for l,u in sel:
        m=(d.la0.between(l,u)&(e>210)&(e<370)).values; D=lambda v:pd.get_dummies(pd.Series(v),dtype=float).values; W=np.c_[D((e[m]//10).astype(int)),D((d.f.values[m]//5).astype(int)*100+(e[m]//30).astype(int)),D(d.park.values[m]),D(d.y.values[m]),d.L.values[m],d.la0.values[m],d.ev0.values[m],(d.ev0.values[m]-90)**2]; P=lambda v:v-W@np.linalg.lstsq(W,v,rcond=None)[0]; Y,E,Z=P(r[m]),P(c[m]*1.),P(z[m]); B=(Z@Y)/(Z@E); O.append((B,np.sqrt(((Z*(Y-B*E))**2).sum())/abs(Z@E),m.sum()))
    return O
S=((10,14),(15,19),(20,24),(25,30),(31,40),(14,30),(14,40)); mc=K(max_iter=200,min_samples_leaf=60).fit(np.c_[gap(d.dist.values),d.la0,d.ev0],d.o); D0=d; T3={'made, at the ground':[],'made, caught 2.5 ft up':[],'made, caught 5 ft up':[]}
for w in range(6):
    o=fly(draws(D0,115+w),'st',parks=1).fillna(0); rng=np.random.default_rng(5+w); C=(rng.random(len(d))<mc.predict_proba(np.c_[gap(o.r.values),d.la0,d.ev0])[:,1])*1
    for n,y in zip(T3,(o.r.values,np.where(C==1,(o.r+o.r5)/2,o.r),np.where(C==1,o.r5,o.r))): T3[n].append([v[0] for v in run(y,C,S)])
print('feet a catch takes off the distance by launch',S,'| six made worlds, mean (error)'); print('  true at 5 ft up        ',T([(o.r5-o.r)[(C==1)&d.la0.between(*s)].mean() for s in S],'%+6.1f'))
for n,v in T3.items(): v=np.array(v); print('  %-22s'%n,' '.join('%+6.1f (%.1f)'%z for z in zip(v.mean(0),v.std(0,ddof=1)/np.sqrt(6))))
g0,g5=[np.array(T3[n]).mean(0) for n in ('made, at the ground','made, caught 5 ft up')]
v=run(d.dist.values.astype(float),d.o.values,S); print('  %-22s'%'MLB',' '.join('%+6.1f (%.1f)'%z[:2] for z in v)); print('  the height it was read at, ft (error)',' '.join('%5.1f (%.1f)'%(5*(z[0]-a)/(b-a),abs(5*z[1]/(b-a))) for z,a,b in zip(v,g0,g5)))
