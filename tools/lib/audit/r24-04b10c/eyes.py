# 4b10c's shared parts: pitches (MLB's or ours) and our own hitters' chance to swing at each, as js/core does it (pitch.js look, manager.js swing), with the levers as numbers.
import sys,os,glob,json,numpy as np,pandas as pd; sys.path.append(os.environ.get('B3PY','/root/b3-audit/py')); from multiprocessing import Pool; from scipy.special import ndtr
T='FF SI FC SL ST CU CH FS'.split(); G=np.array([0,0,0,1,1,1,2,2]); GN=['fast','break','change']; HB=np.array([0,.6,.9,1.2,1.5,1.8,2.2,2.8,3.2,3.5,3.8,4.2])
N='game_pk batter pitcher balls strikes release_speed release_extension pfx_x pfx_z ivb plate_x plate_z sz_top sz_bot'.split(); C='pitch_type stand p_throws description events'.split(); SW=['swinging_strike','swinging_strike_blocked','foul','foul_tip','hit_into_play']
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in N+C,low_memory=False)
    for c in N:
        if c in d: d[c]=pd.to_numeric(d[c],errors='coerce')
    b=os.path.basename(p); d['y']=int(b[8:12]) if '/ruled' in p else 0; d['src']=os.path.basename(os.path.dirname(p)); d['pt']=d.pitch_type.replace({'KC':'CU','CS':'CU','SV':'ST'}); d=d[d.pt.isin(T)&d.plate_x.notna()&d.plate_z.notna()&(d.balls<4)&(d.strikes<3)].copy()
    d['t']=d.pt.map({t:i for i,t in enumerate(T)}).astype(int); d['sw']=d.description.isin(SW).astype(float); d['cs']=(d.description=='called_strike').astype(float); d['take']=d.description.isin(['called_strike','ball','blocked_ball']); d['b']=d.balls.astype(int); d['s']=d.strikes.astype(int); d['x']=d.plate_x; d['z']=d.plate_z; d['miss']=d.description.str.startswith('swinging').fillna(False)
    if 'pfx_z' in d and d.pfx_z.notna().any(): d['v']=d.pfx_z*12; d['h']=d.pfx_x*12
    else: d['v']=np.nan; d['h']=np.nan
    if 'ivb' in d: d['v']=d.v.fillna(d.ivb)
    return d[['y','src','game_pk','batter','pitcher','b','s','t','x','z','v','h','release_speed','release_extension','stand','p_throws','sw','cs','take','miss','sz_top','sz_bot','events']]
def load(x):
    L=[f for p in x.split(',') for f in sorted(glob.glob(p+'/pitches-*.gz'))]
    with Pool(4) as P: d=pd.concat(P.map(one,L)).reset_index(drop=True)
    d['v']=d.v.fillna(d.groupby('t').v.transform('mean')); e=d.release_extension; d['ext']=e.fillna(e.mean() if e.notna().any() else 6.48).clip(4.5,8); d['sp']=d.release_speed.fillna(d.groupby('t').release_speed.transform('mean')); k=['src','y','pitcher']
    f=d[d.t<=1].groupby(k).sp.mean().rename('fb'); d=d.join(f,on=k); d['fb']=d.fb.fillna(d.groupby(k).sp.transform('max')); return d
def fall(sp,ext,v): t=(60.5-ext-3.4)/(sp*.92*5280/3600); return 16.1*t*t-v/12     # feet it drops on its way: gravity over its flight less its own lift
class Eyes:
    "our hitters on a set of pitches; p(levers) = chance to swing at each"
    def __init__(s,d,J,seed=1,own=False):
        j=json.load(open(J)); B=np.array(j['bats'],float); rng=np.random.default_rng(seed); s.S=j['swing']; s.j=j
        i=pd.Series(range(len(B)),index=B[:,0].astype(int)).reindex(d.batter).fillna(0).astype(int).values if own else rng.choice(len(B),len(d),p=B[:,1]/B[:,1].sum())
        s.rec,s.sd,s.lean,s.agg,s.lay=B[i,2:7].T; s.t=d.t.values; s.b=d.b.values; s.k=d.s.values; s.x=d.x.values; s.z=d.z.values; D=np.array([j['side'][t] for t in T],float); s.D=D
        opp=np.where(d.stand==d.p_throws,-1,1)*D[s.t,2]; s.u=1-np.clip(s.rec+.03*opp,0,.98); m=np.where(d.p_throws=='L',-1,1); s.gx=m*(-7-D[s.t,0])/12; s.gz=(16-D[s.t,1])/12
        s.v0=d.fb.values-j['PIT']['velo']; s.fall=fall(d.sp.values,d.ext.values,d.v.values); s.ffall=fall(d.fb.values,d.ext.values,16.); q=np.where(d.stand=='R',-s.x,s.x)>0; s.side=np.where(np.abs(s.x)>.83,np.where(q,s.S['side']['inside'],-s.S['side']['away']),0)
    def edge(s,x,z,r,bot=1.6,top=3.5): a=np.abs(x)-.83; b=np.maximum(bot-z,z-top); return np.where((a>-r)&(b>-r),np.hypot(np.maximum(a+r,0),np.maximum(b+r,0))-r,np.maximum(a,b))
    def seen(s,E):
        "heights he sees: picked up, not picked up"
        if E is None:
            z1=s.z+s.gz; up=lambda h:np.maximum(1.6-h,h-3.5); return s.z,np.where(up(z1)>up(s.z),s.z,z1)
        f=np.array([1.26,1.96,2.20,3.01,3.39,4.45,2.60,3.03])[s.t]-E['at']; lo=np.asarray(E['low'])[s.k]; up=np.array([E.get('top',{}).get(t,0) for t in T])[s.t]+np.asarray(E.get('high',[0,0,0]))[s.k]     # the types' falls: js fallOf
        g=lambda h:np.where(h<1.6,1.6-(1.6-h)*lo,np.where(h>2.55,h+up,h)); sh=np.asarray(E['share'])[s.k]; return g(s.z+sh*f),g(s.z+(sh+E.get('unread',0))*f)
    def p(s,E=None,**o):
        S=s.S; g=lambda k,d:np.asarray(o.get(k,d),float); W=S['type']; line=g('line',S['line'])[s.b,s.k]; take=g('take',S['take'])[s.b,s.k]*(1-S['aggTake']*s.agg); tt=g('ttake',[W[t]['take'] for t in T])[s.t]; take=take*tt/(1-take+take*tt)
        lt=g('lean',[W[t]['lean'] for t in T])[s.t]+np.where(s.k==2,g('two',[W[t]['two'] for t in T])[s.t],0); line=line+s.agg*np.asarray(S['agg'])[s.k]*s.lean/s.j['lean0']+lt; two=o.get('twoSd',S['twoSd']); sd=np.where(s.k==2,np.hypot(s.sd*o.get('sdx',1),two),s.sd*o.get('sdx',1))*np.exp(S['rush']['sd']*s.v0); sd=np.hypot(sd,s.blur) if getattr(s,'blur',None) is not None else sd
        off=s.lean+S['rush']['lean']*s.v0+s.side+o.get('out',S['eyeOut']); x1=s.x+s.gx; x1=np.where(np.abs(x1)>np.abs(s.x),s.x,x1); r=o.get('round',S['eyeRound']); z0,z1=s.seen(E); bt=(o.get('bot',1.6),o.get('top',3.5)); lay=np.where((s.D[s.t,3]>0)&(np.maximum(np.abs(s.x)-.83,np.maximum(1.6-s.z,s.z-3.5))>0),s.lay,0)
        a=ndtr((line-(s.edge(s.x,z0,r,*bt)+lay-off))/sd); b=ndtr((line-(s.edge(x1,z1,r,*bt)-off))/sd); return (1-take)*((1-s.u)*a+s.u*b)
def table(t,k,x,z,*P):
    "524a's table: group x strikes x height over the plate, each of P's means in %, and the pitches"
    m=(np.abs(x)<.83)&(z>=0)&(z<4.2); i=(G[t[m]]*3+k[m])*11+np.digitize(z[m],HB)-1; n=np.bincount(i,minlength=99); return [100*np.bincount(i,p[m],99)/np.maximum(n,1) for p in P]+[n]
