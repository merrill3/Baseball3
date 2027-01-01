# 7b2f55 (724): shared. MLB's low balls with batter's page seconds, the tracked place and our roll's seconds to it; ours off rec55.js's rows. Counts only.
import os,sys,json,csv,glob; H=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(H,'out/'); sys.path.insert(0,os.path.join(H,'../r24-07b2f54')); from lib54 import *
H=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(H,'out/'); from scipy.interpolate import RegularGridInterpolator as RGI; from scipy.optimize import minimize
NM={3:'first',4:'second',5:'third',6:'short'}; EB=[('<75',0,75),('75-95',75,95),('95+',95,200)]; SB=[('<26.5',0,26.5),('26.5-28',26.5,28),('28+',28,40)]; PC=(10,25,50,75,90); K8=(5280/3600)
_r=json.load(open(W+'roll-k75.json')); _t=np.array(_r['t']).reshape(len(_r['ev']),len(_r['la']),40); _t=np.where(_t<0,np.nan,_t); _f=RGI((_r['ev'],_r['la'],np.arange(5,205,5)),_t,bounds_error=False)
def roll(ev,la,r): return _f(np.c_[np.clip(ev,30,120),np.clip(la,-84,10),np.clip(r,5,200)])   # nan: our average ball stops short of it
def fly(d,mph): u=np.clip((d-100)/200,0,1); return .05+d/(mph*K8*(.9+(.68-.9)*u))
def d1(x,z): return np.hypot(x-63.64,z-63.64)
def sprint():
    L=[]
    for y in (2024,2025,2026): s=pd.read_csv(W+'sprint-%d.csv'%y,encoding='utf-8-sig',usecols=['player_id','hp_to_1b','sprint_speed']); s['y']=y; L.append(s)
    return pd.concat(L).rename(columns={'player_id':'batter','hp_to_1b':'tb','sprint_speed':'v'})
def arms():   # the arm page, numbers only: a row a man a year a position
    L=[]
    for y in (2024,2025,2026):
        a=pd.read_csv(W+'pg/arm-%d.csv'%y,encoding='utf-8-sig',usecols=['player_id']+[c+p for p in ('1b','2b','3b','ss') for c in ('total_throws_','arm_')])
        for p,c in ((3,'1b'),(4,'2b'),(5,'3b'),(6,'ss')): q=pd.DataFrame(dict(id=a.player_id,y=y,pos=p,n=pd.to_numeric(a['total_throws_'+c],errors='coerce'),mph=pd.to_numeric(a['arm_'+c],errors='coerce'))).dropna(); L.append(q[q.n>0])
    return pd.concat(L,ignore_index=True)
def mlb55():
    p=W+'m55.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    C='launch_angle launch_speed hit_location des home_team game_year batter events stand on_1b on_2b on_3b outs_when_up game_pk at_bat_number'.split()+['fielder_%d'%i for i in (3,4,5,6)]; L=[]
    for f in sorted(glob.glob(W+'bip/bip-*.csv')):
        d=pd.read_csv(f,encoding='utf-8-sig',usecols=C); d=d[d.launch_angle.notna()&d.launch_speed.notna()&(d.launch_angle<10)&~d.des.fillna('').str.lower().str.contains('bunt')&(d.home_team!='COL')]; c=~d.events.isin(['single','double','triple','field_error'])&d.des.fillna('').str.lower().str.contains(r'\b(?:lines|flies|pops|lined|line drive|fly ball|sharp line)\b')
        of=d.des.fillna('').str.contains('deflected by')&d.des.fillna('').str.extract(r'^(.*?)(?:, deflected by|\. )',expand=False).fillna('').str.contains(r'\bto (?:left|center|right) fielder')
        m=d.hit_location.fillna(0).astype(int); fid=np.select([m==i for i in (3,4,5,6)],[d['fielder_%d'%i] for i in (3,4,5,6)],0)
        L.append(pd.DataFrame(dict(gp=d.game_pk,ab=d.at_bat_number,ev=d.launch_speed,la=d.launch_angle,man=m,of=of,y=d.game_year,batter=d.batter,fid=fid,hit=d.events.isin(['single','double','triple']),err=d.events=='field_error',caught=c,L=(d.stand=='L')*1,bases=d.on_1b.notna()*1+d.on_2b.notna()*2+d.on_3b.notna()*4,outs=d.outs_when_up)))
    m=pd.concat(L,ignore_index=True).drop_duplicates(['gp','ab'],keep='last'); j=nback().rename(columns={'game_pk':'gp','at_bat_number':'ab'}); j['x'],j['z'],j['ax'],j['az']=j.ix+7,j.iy-6.5,j.sx+7,j.sy-6.5
    m=m.merge(j[['gp','ab','pos','x','z','ax','az','way']],on=['gp','ab'],how='left').merge(sprint(),on=['y','batter'],how='left').drop(columns=['gp','ab']); a=arms().rename(columns={'id':'fid','pos':'man'}); m=m.merge(a[['fid','y','man','mph']],on=['fid','y','man'],how='left')
    m.loc[m.of,'man']=0; m['trk']=m.man.between(3,6)&(m.pos==m.man)&m.x.notna(); m=m.reset_index(drop=True); add(m); m.to_pickle(p); return m
def add(d): d['r']=np.hypot(d.x,d.z); d['d']=d1(d.x,d.z); d['t0']=roll(d.ev,d.la,d.r); d['front']=rule(d.ax,d.az,d.x,d.z,json.load(open(os.path.join(H,'../r24-07b2f54/out/rule.json'))))==0
CN='ev la code who bases outs v L k6 late box sm px pz sx sz dive chose T0 up ran xfer hurry dth flt cov tb t1 carries cb cm arm rf fum _'.split()
def ours55(arm):   # x, z, ax, az on MLB's squares, as MLB's; the true ones kept as px, pz, sx, sz
    a=[]
    for s in SE: q=np.fromfile(W+'s55/%s-%d.c55'%(arm,s),'f4').reshape(-1,35); a.append(np.c_[q,np.full(len(q),s)])
    o=pd.DataFrame(np.concatenate(a).astype(float),columns=CN+['y']); o['man']=(o.who+1).astype(int); o['hit']=o.code>=8; o['err']=o.code==7; o['caught']=o.k6==5; o['L']=o.L.astype(int); o['trk']=o.man.between(3,6)&(o.sm==o.who)
    G=lambda v,a:np.round((v-a)/15)*15+a; o['x'],o['z'],o['ax'],o['az']=G(o.px,0),G(o.pz,.5),G(o.sx,0),G(o.sz,.5); add(o); o['tbp']=clk(o.v)+o.box; return o
def clk(v): return clock(90.,v,0.)-(TAU-v/40)
def clock(d,v,v0):
    v=np.asarray(v,float); t=d/v+TAU*.8
    for _ in range(12): e=np.exp(-t/TAU); t=t-(v*t-v*TAU*(1-e)-d)/np.maximum(1e-6,v*(1-e))
    return t
TAU=.74
def err(x,w,y,q=50): v=[wq(x[y==k],w[y==k],(q,))[0] for k in np.unique(y)]; return np.nanstd(v,ddof=1)/np.sqrt(len(v))
def pc(x,w=None,f='%.2f'): x=np.asarray(x,float); w=np.ones(len(x)) if w is None else np.asarray(w,float); k=~np.isnan(x); return ' '.join(f%v for v in wq(x[k],w[k],PC))
class Out:
    def __init__(s,n): s.f=open(OUT+n,'w')
    def __call__(s,*a,show=True):
        t=' '.join(str(x) for x in a); print(t,file=s.f); s.f.flush()
        if show: print(t)
