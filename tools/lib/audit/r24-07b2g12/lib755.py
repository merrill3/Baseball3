# 7b2g12 (755): shared. Every swing, MLB's and ours, with the bat's climb and direction. Counts and fitted numbers only.
import sys,os,glob,numpy as np,pandas as pd; from multiprocessing import Pool
W='/root/w'; SEEDS=(631,632,633,634); TY='FF SI FC SL ST CU CH FS'.split(); KN=('fastballs','breaking','off-speed'); K3=['game_pk','at_bat_number','pitch_number']
UC='game_pk game_year at_bat_number pitch_number batter des description stand home_team launch_speed launch_angle intercept_ball_minus_batter_pos_y_inches plate_x plate_z release_speed bat_speed attack_angle attack_direction balls strikes pitch_type'.split()
SW='route game who high inn p R type mph ins z vaa vz bs dv dvT aa dep out0 out1 spot end x woff mean wide reach usual aim lk csd over meet sqh hz gs ne la ev ad tm balls st bytime push row'.split()
def _rd(f): d=pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=UC); d['bunt']=d.des.fillna('').str.lower().str.contains('bunt'); return d.drop(columns='des')
def theirs():
    p=W+'/m755.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    L=[]
    with Pool(4) as P:
        for j,k in ((2,'bip'),(1,'foul'),(0,'miss')): d=pd.concat(P.map(_rd,sorted(glob.glob(W+'/%s/%s-*.csv'%(k,k)))),ignore_index=True).drop_duplicates(K3); L.append((d[~d.bunt] if j==2 else d[d.description=='foul'] if j==1 else d).assign(res=j))
    d=pd.concat(L,ignore_index=True).drop_duplicates(K3); d=d[d.home_team!='COL'].reset_index(drop=True); R=(d.stand=='R').values; s=np.where(R,-1.,1.); pt=d.pitch_type.fillna('').replace({'KC':'CU','CS':'CU','SV':'ST'})
    m=pd.DataFrame(dict(y=d.game_year.astype(int),who=pd.factorize(d.batter)[0],R=R,t=pt.map({k:i for i,k in enumerate(TY)}).fillna(-1).astype(int),mph=d.release_speed,ins=d.plate_x*s,z=d.plate_z,bs=d.bat_speed,dep=d.intercept_ball_minus_batter_pos_y_inches,aa=d.attack_angle,ad=-d.attack_direction,la=d.launch_angle,ev=d.launch_speed,balls=d.balls,st=d.strikes,res=d.res,route=-1))
    m['kind']=np.where(pt.isin(['FF','SI','FC']),0,np.where(pt.isin(['CH','FS','FO','SC']),2,1)); m['unit']=m.who*2+R; m['mlb']=True; m.to_pickle(p); return m
B=dict(per=1.513,fast=.21,foot=3.03,up=-.99,mean=-1.0812,sd=3.1,x=[-14.8,-5.8,9.4,18.6],y=[-1.96,-1.41,.03,1.45],side=[.1705,.1243,.0859],high=[.1289,.1262,.1031],at=28.8)
def points(d): # SWING.bat's line without the lean and the draw (pitch.js, `points`)
    t=d.t.values; m=np.where(t==2,1,np.where(t<2,0,2)); f=lambda c:np.array(B[c])[m]; i=d.ins.values; h=d.z.values-2.4; turn=1+f('side')*np.clip(i,-1.5,1.5)+f('high')*np.clip(h,-1.5,1.5)
    return B['per']*turn*(d.mph.values/88)**B['fast']*(d.meets.values-B['at'])+B['foot']*i+B['up']*h+B['mean']+np.interp(d.vz.values,B['x'],B['y'])
def mine():
    p=W+'/o755.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    L=[]
    for s in SEEDS: d=pd.DataFrame(np.fromfile(W+'/s749/joined3-%d.sw.f32'%s,'f4').reshape(-1,46).astype(float),columns=SW); d['y']=s; L.append(d)
    d=pd.concat(L,ignore_index=True); d=d[d.high!=1].reset_index(drop=True); d['t']=d.type.round().astype(int); d['R']=d.R==1; d['res']=np.where(d.route==0,0,np.where(d.route>=6,2,1)); d['kind']=np.where(d.t<=2,0,np.where(d.t>=6,2,1)); d['who']=d.who.astype(int); d['unit']=pd.factorize(d.y*1e5+d.who*2+d.R)[0]
    d['meets']=d.dep; r=(d.ad-points(d)); hit=(d.res>0).values; lean=r[hit].groupby(d.unit[hit]).mean(); e=(r-d.unit.map(lean))[hit]; print("bat's line on our touched balls: what is left, SD %.2f (line's own 3.1), slope on depth %+.3f, side %+.3f, height %+.3f, speed %+.3f; leans' SD %.2f"%(e.std(),*(np.polyfit(d[c][hit],e,1)[0] for c in ('meets','ins','z','mph')),lean.std()))
    g=np.random.default_rng(755); d.loc[~hit,'ad']=(points(d)+d.unit.map(lean).fillna(0)+g.normal(0,B['sd'],len(d)))[~hit]; d.loc[~hit,'dep']=np.nan; d['la']=np.round(d.la); d['mlb']=False
    d=d['y who unit R t kind mph ins z bs dep meets aa ad la ev balls st res route mlb'.split()]; d.to_pickle(p); return d
def own(q,floor=50,lim=None,noise=0,seed=1): # d: less the hitter's own mean over all tracked swings
    if noise: q=q.assign(bs=q.bs+np.random.default_rng(seed).normal(0,noise,len(q)))
    q=q[q[['bs','ins','mph','z']].notna().all(axis=1)&(q.bs>=floor)]; g=q.groupby('unit').bs; q=q.assign(d=q.bs-q.unit.map(g.mean()),nu=q.unit.map(g.size())); q=q[q.nu>=50]
    return (q if lim is None else q[q.d.abs()<=lim]).reset_index(drop=True)
vcl=lambda q:np.where(q.kind==0,np.digitize(q.mph,[93,96]),3+np.digitize(q.mph,[80,86]))
gx=lambda q:np.clip(np.floor(q.ins/.25),-8,8)*100+np.clip(np.floor(q.z/.25),0,20)
dst=lambda q:np.digitize(q.dep,np.arange(12,49,3)) # 0 under 12 .. 13 past 48
cell84=lambda q:(q.kind*28+dst(q)*2+(q.st>=2)).values.astype(int)
grid=lambda q:(vcl(q)*1e6+gx(q)*1e2+q.balls*10+q.st).values
DE5=[-20,-7,7,20]
SL=lambda q:[('all',np.ones(len(q),bool))]+[(str(y),(q.y==y).values) for y in sorted(q.y.unique())]
def fe(q,y,c,lim=6,lo=None,x=None): # slope of y on d inside cells, points a mph; error: MLB batters' clusters or years, ours seasons
    x=q.d.values if x is None else x; i=(np.abs(x)<=lim) if lo is None else (x>lo)&(x<lim); i&=np.isfinite(y); x=x[i]; y=np.asarray(y,float)[i]; c=np.asarray(c)[i]; yr=q.y.values[i]; who=q.who.values[i]
    def one(x,y,c,w=None):
        c=pd.factorize(c)[0]; n=np.bincount(c); a=x-(np.bincount(c,x)/n)[c]; b=y-(np.bincount(c,y)/n)[c]; s=(a*a).sum(); r=(a*b).sum()/s
        if w is None: return r
        e=np.bincount(pd.factorize(w)[0],a*(b-r*a)); return r,np.sqrt((e*e).sum())/s
    Y=np.array([one(x[yr==t],y[yr==t],c[yr==t]) for t in np.unique(yr)]); s=Y.std(ddof=1)/np.sqrt(len(Y)); r,cl=one(x,y,c,who)
    return r,max(s,cl) if q.mlb.iloc[0] else s,Y
def f3(t): r,s,Y=t; return '%+.2f (%.2f) [%s; gap %.2f]'%(r,s,' '.join('%+.2f'%v for v in Y),Y.max()-Y.min())
def wq(v,w,p): i=np.argsort(v,kind='stable'); v=v[i]; c=np.cumsum(w[i]); return [v[min(np.searchsorted(c,a/100*c[-1]),len(v)-1)] for a in p]
def line(n,a,f='%5.1f'): print('  %-34s'%n,' '.join('   ..' if not np.isfinite(x) else f%x for x in a))
