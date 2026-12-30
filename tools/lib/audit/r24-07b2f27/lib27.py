# 7b2f27 (696): shared. 695's MLB and ours with what this step adds: MLB's runner's sprint, two flags from the words (only flags kept), feet from second on the 15 ft squares, went and out at second; ours' race at second (rec27.js). Counts only.
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2f26')); from lib26 import *; from scipy.stats import norm
EV=((0,75),(75,90),(90,200)); en=('under 75','75 to 90','90 up'); nm={1:'pitcher',2:'catcher',3:'first',4:'second',5:'third',6:'short'}; B2=(0.,127.28)
def mlb27():
    p=W+'m27.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    m=mlb26(); L=[]; Q={(y,int(r['player_id'])):float(r['sprint_speed']) for y in Y for r in csv.DictReader(open(W+'sprint-%d.csv'%y,encoding='utf-8-sig')) if r['sprint_speed']}
    for f in sorted(glob.glob(W+'bip/bip-*.csv')):
        d=pd.read_csv(f,encoding='utf-8-sig',usecols='launch_angle launch_speed des home_team game_year events on_1b p_throws game_pk at_bat_number'.split()); s=d.des.fillna(''); d=d[d.launch_angle.notna()&d.launch_speed.notna()&(d.launch_angle<10)&~s.str.lower().str.contains('bunt')&(d.home_team!='COL')]; s=d.des.fillna('')
        n=s.str.count(r'pitcher|catcher|first baseman|second baseman|shortstop|third baseman'); L.append(pd.DataFrame(dict(gp=d.game_pk,ab=d.at_bat_number,ev2=d.launch_speed,men=n,thr=(d.events=='field_error')&s.str.contains('throwing error'),lhp=d.p_throws=='L',r1=[Q.get((a,b),np.nan) for a,b in zip(d.game_year,d.on_1b)])))
    x=pd.concat(L,ignore_index=True).drop_duplicates(['gp','ab'],keep='last').reset_index(drop=True).drop(columns=['gp','ab']); assert len(x)==len(m) and (x.ev2==m.ev).all(),'rows differ'; m=m.join(x)
    m['d2']=np.hypot(m.px-B2[0],m.pz-B2[1]); m['out2']=m.turn|(m.e=='force_out'); m['went']=m.out2|m.e.isin(['fielders_choice','fielders_choice_out']); m['wild']=m.thr; m['out1']=m.e.isin(['field_out'])&~m.went; m['w']=1.; m.to_pickle(p); return m
SC='inf T0_ up_ rdy td2 fl cv tb2 s0 go run spd going car2 ran_ lost_ xf X Z ft tbat cb cm t1 z_'.split()
def ours27(m,arm='t6'):
    o=ours26(arm,m); a=np.concatenate([np.fromfile(W+'s26/%s-%d.f32.s'%(arm,s),'f4').reshape(-1,25) for s in SE]).astype(float); assert len(a)==len(o); o=o.join(pd.DataFrame(a,columns=SC)); r=np.random.default_rng(4); G=lambda v,b:np.round((v-b)/15)*15+b+r.uniform(-7.5,7.5,len(v))
    o['d2']=np.hypot(G(o.x,7)-B2[0],G(o.z,-6.5)-B2[1]); o['chose']=(o.inf==1)&(o.cb==2); o['wild']=o.chose&(o.code==7)&(o.el!=1); o['went']=o.chose&(o.code!=7); o['out2']=o.chose&o.code.isin([5,6]); o['turn']=o.code==5; o['out1']=o.code.isin([1,2,3,4]); o['mar']=o.run-o.tb2; return o
def sets(): m=mlb27(); o=ours27(m); f=lambda d:d[(d.bases==1)&(d.outs<2)&d.end.between(1,6)].copy(); return f(m),f(o)
def pc(d,q,w=None):   # of 100, its error (binomial or the seasons' spread), the seasons
    x=q(d).values*1.; w=np.ones(len(d)) if w is None else w; n=w.sum()**2/(w**2).sum(); p=(x*w).sum()/w.sum(); v=[(x*w)[(d.y==y).values].sum()/w[(d.y==y).values].sum() for y in sorted(d.y.unique())]; return 100*p,100*se(p,n,v),[100*z for z in v]
def won(d): return d[d.went]
f0=lambda v:' '.join('%.0f'%x for x in v); f1=lambda v:' '.join('%.1f'%x for x in v)
def go(o,d=0.,bar=0.):   # each of our plays again: chance he throws to second, and of the out there; d: seconds the ball is later, bar: seconds more he asks
    a=o.mar.values-d; k=o.end.values; g=np.where(k==3,norm.cdf((a-.45-bar)/.3),np.where(k==1,norm.cdf((a-1.-bar)/.4),(a>.12+bar)*1.)); return g,g*1/(1+np.exp(-np.clip(a/.07,-30,30)))
