# 7b2f36 (705): shared. 703's MLB and ours, with 704's flag for outs caught in the air, outs at third, rec36.js's rows; himself or fed; a replay of the near balls under each form. Counts only.
import os,sys,json; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2f34')); from lib34 import *
N36='is36 nup nrdy nfl ncv ncar nv0 ntl nsp nfed'.split(); ACC=json.load(open(W+'acc36.json')) if os.path.exists(W+'acc36.json') else None
def mlb36():
    p=W+'m36.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    m=mlb34(); L=[]
    for f in sorted(glob.glob(W+'bip/bip-*.csv')):
        d=pd.read_csv(f,encoding='utf-8-sig',usecols='launch_angle launch_speed des home_team events game_pk at_bat_number'.split()); s=d.des.fillna('').str.lower(); d=d[d.launch_angle.notna()&d.launch_speed.notna()&(d.launch_angle<10)&~s.str.contains('bunt')&(d.home_team!='COL')]; s=d.des.fillna('').str.lower()
        L.append(pd.DataFrame(dict(gp=d.game_pk,ab=d.at_bat_number,ev4=d.launch_speed,air=s.str.contains(r'\b(?:lines|flies|pops) (?:out|into)')&~d.events.isin(['single','double','triple','field_error']),at3=s.str.contains(r'out at 3rd'))))
    x=pd.concat(L,ignore_index=True).drop_duplicates(['gp','ab'],keep='last').reset_index(drop=True).drop(columns=['gp','ab']); assert len(x)==len(m) and (x.ev4==m.ev).all(),'rows differ'; m=m.join(x)
    m['self']=m.out2&(m.men==np.where(m.turn,2,1)); m['d3']=np.hypot(m.px+B2[1]/2,m.pz-B2[1]/2); m['rs']=m.r1; m.to_pickle(p); return m
def ours36(m,arm):
    p=W+'o36-%s.pkl'%arm
    if os.path.exists(p): return pd.read_pickle(p)
    o=ours34(m,arm); a=np.concatenate([np.fromfile(W+'s31/%s-%d.f32.n'%(arm,s),'f4').reshape(-1,10) for s in SE]).astype(float); assert len(a)==len(o); o=o.join(pd.DataFrame(a,columns=N36))
    o['air']=(o.inf!=1)&(o.k==5); o['self']=o.went&(o.car2==1)
    r=np.random.default_rng(4); G=lambda v,b:np.round((v-b)/15)*15+b+r.uniform(-7.5,7.5,len(v)); o['gx'],o['gz']=G(o.x,7),G(o.z,-6.5); o['d3']=np.hypot(o.gx+B2[1]/2,o.gz-B2[1]/2); o.to_pickle(p); return o
FD=lambda d:F1(d)[lambda x:~x.air]
def runt(d,v,v0):   # the game's runTime
    a=ACC; v0=np.minimum(v0,v); da=(v*v-v0*v0)/(2*a); return np.where(d<=0,0,np.where(d<=da,(np.sqrt(v0*v0+2*a*np.maximum(d,0))-v0)/a,(v-v0)/a+(d-da)/v))
def near(o,form,x):   # gone, fed, the new arrival under the rule and a form's one number
    q=(o.is36==1).values; up=o.nup.values; rel=np.maximum(o.nrdy.values,up+(x if form=='a' else 0)); feed=np.maximum(rel+o.nfl.values,o.ncv.values); car=up+runt(o.ntl.values,np.maximum(1,o.nsp.values),(x if form=='c' else 0)*o.nv0.values)
    f=feed<car; t=np.minimum(feed,car); bar=.0936+.0318*o.td2.values/10
    if form=='b': bar=np.maximum(bar,x)
    return np.where(q,(o.seen.values+o.tb2.values-t>bar)*1.,o.went.values*1.),q&f,np.where(q,t,o.tb2.values)
SPD=[('under 75',0,75),('75 up',75,200)]; ROW=[(p,t,a,b) for p in (4,6) for t,a,b in SPD]
ck=lambda d,p,a,b,lo_=0,hi_=30:((d.end==p)&(d.ev>=a)&(d.ev<b)&(d.d2>=lo_)&(d.d2<hi_)).values
