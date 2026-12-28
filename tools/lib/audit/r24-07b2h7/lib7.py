# 7b2h7's shared parts: 515's gates read at the ground (606's and 612's own rows) for any flight.   from lib7 import *
import sys; sys.path.insert(0,__import__('os').environ.get('H6','/home/user/Baseball3/tools/lib/audit/r24-07b2h6')); from lib6 import *; O7=os.path.dirname(os.path.abspath(__file__))+'/out/'
def ready(d):
    d['has']=d.aa.between(-30,50); m=d.aa.where(d.has).groupby([d.la//3,d.p//10,d.R]).transform('mean'); d['aa']=d.aa.where(d.has,m.fillna(9.)); d['L']=(~d.R)*1.; d['la0']=d.la.astype(float); d['ev0']=d.ev; return d.reset_index(drop=True)
D=pd.read_pickle('/root/w/f.pkl'); D=D[(D.ev>=64)&(D.ev<114)&D.la.between(10,60)&D.dist.notna()&D.p.notna()&(D.p.abs()<=45)&~D.foul&(D.park!='COL')&(D.dist>60)].copy(); D=ready(D); D['elev']=806.   # 606's balls for feet
m=pd.read_pickle(TMP+'/time.pkl'); m=m[(m.wall==0)&(m.home_team!='COL')&m.launch_angle.between(10,60)&m.launch_speed.between(64,114)&m.t.notna()&m.d.notna()].reset_index(drop=True); f_=np.degrees(np.arctan2(m.hc_x-126,205-m.hc_y)); R_=m.stand=='R'
S=pd.DataFrame(dict(ev0=m.launch_speed,la0=m.launch_angle.astype(float),p=(f_*np.where(R_,-1,1)).clip(-45,45),L=(~R_)*1.,aa=m.attack_angle.where(m.attack_angle.between(-30,50)).fillna(4+.3*m.launch_angle),elev=m.home_team.map(ELEV).astype(float),dist=m.hit_distance_sc,y=m.y,out=m.out.astype(int),game_pk=m.game_pk.astype(int),t=m.t-53./(m.release_speed*1.4667*.955),has=m.attack_angle.between(-30,50)))   # 612's chances for seconds
SL=np.interp(S.la0,[12,16,20,24,28,32.5,37.5,42.5],[.0106,.0128,.0145,.0154,.008,.0018,.0012,.0007]); LB=list(range(15,60,5)); SIDE=((-46,-30),(-30,-15),(-15,15),(15,30),(30,46)); wD,wS=draws(D,301),draws(S,612)
def at28(k0,y):
    o=[]
    for a,b in SIDE: k=(k0&(D.p>=a)&(D.p<b)&(D.ev0>=88)&(D.ev0<112)&(D.la0>=20)&(D.la0<40)).values&np.isfinite(y); x=D[k]; v=x.ev0-100; l=(x.la0-28)/10; X=np.column_stack([np.ones(len(x)),v,l,l*l,v*l,v*v,(x.p-(a+b)/2)/10]); o.append(np.linalg.lstsq(X,y[k],rcond=None)[0][0])
    return np.array(o)
def fl(q=None,mul=None): return fly(wD,'f7',levers=q,mul=mul,parks=1),fly(wS,'t7',levers=q,mul=mul,parks=1)
def feet(o,k,B=None): e=np.clip(o.r-(D.dist if B is None else B),-90,90); return np.array([np.nanmean(e[k&(D.la0>=a)&(D.la0<a+5)]) for a in LB])
def secs(o,k,B=None,tB=None): z=np.clip(o.t-((S.t if tB is None else tB)-SL*((S.dist if B is None else B)-o.r)),-1,1); return np.array([np.nanmean(z[k&S.has&(S.la0>=a)&(S.la0<a+5)]) for a in LB])
def hang(o,k,B=None,tB=None): z=np.clip(o.t-((S.t if tB is None else tB)-SL*((S.dist if B is None else B)-o.r)),-1,1); return np.array([np.nanmean(z[k&S.has&(S.p>=u)&(S.p<v)&S.la0.between(20,39)]) for u,v in SIDE])
def five(o,k,B=None): return at28(k,o.r.values)-at28(k,(D.dist if B is None else B).values.astype(float))
YR={'2024':lambda d:d.y==2024,'2026':lambda d:d.y==2026,'2025':lambda d:d.y==2025,'24+26':lambda d:d.y!=2025,'all':lambda d:d.y>0}
def gates(nm,q=None,mul=None,o=None,odd=False,**k):
    a,b=o or fl(q,mul); print('\n## '+nm); g=lambda d:(d.game_pk%2==1) if odd else (d.y>0)
    for y,h in YR.items():
        u,v,w,z=feet(a,h(D)&g(D),**{x:y_ for x,y_ in k.items() if x=='B'}),secs(b,h(S)&g(S)),five(a,h(D)&g(D)),hang(b,h(S)&g(S)); print('%-6s feet'%y,T(u,'%+5.1f'),'out %d |'%sum(abs(u)>3.045),'secs',T(v,'%+6.3f'),'out %d |'%sum(abs(v)>.0505),'sides',T(w,'%+5.1f'),'out %d |'%sum(abs(w)>1.55),'hang by side',T(z,'%+5.2f'))
    return a,b
