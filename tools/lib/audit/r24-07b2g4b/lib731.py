# 7b2g4b (731): shared. MLB's balls in play (728's fetch.sh) and ours (play.sh) on the same names; the bench's caller; tracked places (692's ruler, as groups5.py has it). Counts only.
import os,glob,sys,json,subprocess,tempfile,numpy as np,pandas as pd
from multiprocessing import Pool
W='/root/w'; SEEDS=(631,632,633,634); H=os.path.dirname(os.path.abspath(__file__)); Q=[10,25,50,75,90]
C='game_pk game_year at_bat_number batter des events hit_location stand home_team launch_speed launch_angle hc_x hc_y attack_angle attack_direction swing_path_tilt intercept_ball_minus_batter_pos_y_inches plate_x plate_z release_speed bat_speed'.split()
def one(f): return pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=C)
def mlb():
    p=W+'/m731.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    with Pool(4) as P: d=pd.concat(P.map(one,sorted(glob.glob(W+'/bip/bip-*.csv'))),ignore_index=True).drop_duplicates(['game_pk','at_bat_number'])
    d=d[~d.des.fillna('').str.lower().str.contains('bunt')]; s=np.where(d.stand=='R',-1.,1.)
    m=pd.DataFrame(dict(y=d.game_year,game=d.game_pk,ab=d.at_bat_number,who=d.batter,R=d.stand=='R',mph=d.release_speed,ins=d.plate_x*s,z=d.plate_z,bs=d.bat_speed,aa=d.attack_angle,ad=-d.attack_direction,dep=d.intercept_ball_minus_batter_pos_y_inches,tl=d.swing_path_tilt,la=d.launch_angle,ev=d.launch_speed,p=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y))*s,high=d.home_team=='COL',
        man=d.hit_location.fillna(0).astype(int),hit=d.events.isin(['single','double','triple'])*1,err=(d.events=='field_error')*1)).reset_index(drop=True)
    m['u']=m.la-m.aa; m['lost']=(1-m.ev/(1.23*m.bs+.2116*m.mph)).clip(0,.7); m.to_pickle(p); return m
N='game who R type mph ins z bs aa ad dep dep0 u la ev off tlz hz res p code high x1 x2 path wild lost mid y aim stray'.split()
def ours(fouls=False):
    L=[]
    for s in SEEDS: d=pd.DataFrame(np.fromfile(W+'/s731/joined-%d.f32'%s,'f4').reshape(-1,31).astype(float),columns=N); d['y0']=d.y; d['y']=s; L.append(d)
    d=pd.concat(L,ignore_index=True); d=d[d.game>=0]; d=d[(d.res>=(0 if fouls else 2))].reset_index(drop=True); d['R']=d.R==1; d['high']=d.high==1; d['la0']=d.la; d['la']=np.round(d.la); return d
def tracked(d,draws=4,seed=1): # d: MLB rows, launch under 10. A ball joined to its own tracked play takes its own place. Returns (and shares: infielders' balls, own place, no cell) draws x n places, degrees to pull: infielders' balls from tracked balls of the same man, result, side, 10 mph band, launch half and year (looser where under 20), the rest the written mark
    j=pd.read_pickle(W+'/j.pkl'); j=j[(j.launch_angle<10)&((j.hit==0)|(j.hit_location==j.pos))]; r=np.random.default_rng(seed); out=np.tile(d.p.values,(draws,1)); b=lambda e:np.clip(np.floor((e-45)/10),0,6)
    cell=lambda ev,la:(b(ev),(la>=-10)*1); jb,jl=cell(j.launch_speed.values,j.launch_angle.values); db,dl=cell(d.ev.values,d.la.values); tx,ty=j.tx.values,j.ty.values; jR=(j.stand=='R').values
    own=pd.Series(np.arange(len(j)),index=pd.MultiIndex.from_arrays([j.game_pk.values.astype(int),j.at_bat_number.values.astype(int),j.pos.values.astype(int)])); own=own[~own.index.duplicated()]; oi=own.reindex(pd.MultiIndex.from_arrays([d.game.values.astype(int),d.ab.values.astype(int),d.man.values])).values; has=~np.isnan(oi)
    J=pd.DataFrame(dict(a=j.pos.values.astype(int),h=j.hit.values,e=j.err.values,R=jR,b=jb,l=jl,y=j.y.values)); D=pd.DataFrame(dict(a=d.man.values,h=d.hit.values,e=d.err.values,R=d.R.values,b=db,l=dl,y=d.y.values)); todo=D.a.between(3,6).values&~has; inf=D.a.between(3,6).mean(); w=oi[has].astype(int); e=r.uniform(-7.5,7.5,(2,draws,len(w))); out[:,has]=np.degrees(np.arctan2(tx[w]+e[0],ty[w]+e[1]))*np.where(D.R.values[has],-1,1)
    for keys in (list('aheRbly'),list('aheRbl'),list('aheRb'),list('aheR')):
        G=J.groupby(keys).indices
        for k,i in D[todo].groupby(keys).groups.items():
            t=G.get(k)
            if t is None or len(t)<20: continue
            i=np.asarray(i); w=t[r.integers(0,len(t),(draws,len(i)))]; e=r.uniform(-7.5,7.5,(2,)+w.shape); out[:,i]=np.degrees(np.arctan2(tx[w]+e[0],ty[w]+e[1]))*np.where(D.R.values[i],-1,1); todo[i]=False
    return out,(inf,has.mean(),todo.mean())
def bench(d,arms,draws=8,redraw=True,path=None,wild=None,tlt=None): # [arm] -> draws x n aimed places; last: arm 0 off the bat
    a=np.column_stack([d.ad,d.ins,d.u,d.la if 'la0' not in d else d.la0,d.ev,(~d.R)*1.,d.lost,np.zeros(len(d)) if path is None else path,np.ones(len(d)) if wild is None else wild,np.ones(len(d)) if tlt is None else tlt]).astype('f4')
    def go(ix): # one process an arm
        t=tempfile.mktemp(dir=W); a.tofile(t+'.i'); json.dump([ix],open(t+'.a','w')); return t,subprocess.Popen(['node',H+'/bench.js',t+'.i',t+'.o',str(draws),t+'.a'],env=dict(os.environ,REDRAW='1' if redraw else '0',LEVERS=open(H+'/../r24-07b2pt1/arms/joined.json').read()))
    res=[]
    for s in range(0,len(arms),4):
        P=[go(x) for x in arms[s:s+4]]
        for t,p in P:
            assert p.wait()==0; o=np.fromfile(t+'.o','f4').reshape(2,len(d),draws).transpose(0,2,1).astype(float); res.append(o)
            for e in '.i .o .a'.split(): os.remove(t+e)
    return [o[0] for o in res],res[0][1]
def marks(p,y,q=Q): # draws x n, years -> mean of years' percentiles, error
    p=np.atleast_2d(p); v=np.array([np.percentile(p[:,y==k],q) for k in np.unique(y)]); m=v.mean(0); x=np.sort(p[0]); n=len(x); z=np.array(q)/100; k=np.sqrt(z*(1-z)*n); c=(x[np.clip((z*n+k).astype(int),0,n-1)]-x[np.clip((z*n-k).astype(int),0,n-1)])/2
    return m,np.maximum(c,v.std(0,ddof=1)/np.sqrt(len(v)))
def sh(f,y): v=np.array([np.atleast_2d(f)[:,y==k].mean() for k in np.unique(y)])*1000; n=len(y); m=v.mean(); return m,max(np.sqrt(m*(1000-m)/n),v.std(ddof=1)/np.sqrt(len(v)))
T=lambda v,f='%5.1f':' '.join(f%x for x in v)
B3=((-99,75,'under 75'),(75,95,'75 to 95'),(95,199,'95 up')); S2=((True,'right'),(False,'left'))
