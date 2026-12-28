# 7b2g4's shared parts: directions of balls in play, MLB's (infielders' marks at Savant's tracked point, 540a; the rest as written) and ours, pull +; launch as Savant writes it (whole degrees).   from dd import *
import os,sys; ME4=os.path.dirname(os.path.abspath(__file__)); AR4=list(sys.argv); sys.path.insert(0,ME4+'/../r24-07b2g2a'); from g3 import *; import glob
Q7=[.05,.1,.25,.5,.75,.9,.95]; D5=np.arange(-45,46,5); BL=dict(low=(-90,9),mid=(10,25),air=(26,90)); BS=dict(soft=(0,85),firm=(85,95),hard=(95,130))
def rnd(x,s=0): return np.floor(x+np.random.default_rng(s).uniform(-.05,.05,len(x))+.5)
def mlb():
    o=pd.concat([pd.read_csv(f,usecols=['game_date','game_pk','at_bat_number','stand','p_throws','launch_speed','launch_angle','events','des','hc_x','hc_y','hit_location','home_team','batter'],low_memory=False) for f in glob.glob('/root/w/bip/bip-*.csv')]).drop_duplicates(['game_pk','at_bat_number'])
    o=o[~o.des.fillna('').str.contains(r'\bbunt')&o.launch_speed.notna()&o.launch_angle.notna()&o.hc_x.notna()]; q=pd.read_pickle('/root/w/g2-low.pkl')[['game_pk','at_bat_number','q','how']]; o=o.merge(q,on=['game_pk','at_bat_number'],how='left')
    o['w']=np.degrees(np.arctan2(o.hc_x-126,205-o.hc_y)); o['q']=o.q.fillna(o.w); s=np.where(o.stand=='R',-1,1); o['land']=o.q*s; o['written']=o.w*s; o['R']=o.stand=='R'; o['ev']=o.launch_speed; o['la']=o.launch_angle; o['yr']=o.game_date.str[:4].astype(int); return o[(o.land.abs()<=47)&(o.home_team!='COL')].reset_index(drop=True)
def ours(a,seeds=(104,105,106,107)):
    x=played(a,list(seeds)); x=x[(x.c==2)&x.land.notna()&(x.land.abs()<=47)&~x.parkname.str.contains('Mile|Denver|Colorado')].copy(); x['la0']=x.la; x['la']=rnd(x.la); return x.reset_index(drop=True)
def sel(x,l='low',s=None,R=None):
    k=(x.la>=BL[l][0])&(x.la<=BL[l][1]); 
    if s: k&=(x.ev>=85) if s=='85 up' else (x.ev>=BS[s][0])&(x.ev<BS[s][1])
    return x[k&(x.R==R)] if R is not None else x[k]
def H(v,w=None): h=np.histogram(np.clip(v,-44.99,44.99),D5,weights=w)[0]; return 1000*h/h.sum()
def off(a,b): return abs(H(a)-H(b)).sum()/2   # of 1,000 balls, how many sit in the wrong 5 degrees
# our balls read as MLB's are: a ball MLB would track sits in a 15 ft cell (its middle on 15 k; 15 k + .5), at the distance MLB's have there, then spread over the cell; the rest stay as they are
GX=lambda x:15*np.round(x/15); GY=lambda y:15*np.round((y-.5)/15)+.5; _g=None
def gridded(land,R,ev,seed=2):
    global _g
    if _g is None: _g=pd.read_pickle('/root/w/g4-low.pkl'); _g=_g[(_g.q.abs()<=47)]; _g=_g.sample(frac=1,random_state=1)
    r=np.random.default_rng(seed); s=np.where(R,-1,1); raw=land*s; out=raw.copy(); b=np.clip(((raw+48)//3).astype(int),0,31); e=np.digitize(ev,[80,90,100]); gb=np.clip(((_g.q.values+48)//3).astype(int),0,31); ge=np.digitize(_g.launch_speed.values if 'launch_speed' in _g else np.full(len(_g),90),[80,90,100]); gR=(_g.stand=='R').values; cx,cy=_g.cx.values,_g.cy.values
    for sd in (True,False):
        for k in range(32):
            for q in range(4):
                i=np.flatnonzero((np.asarray(R)==sd)&(b==k)&(e==q)); t=np.flatnonzero((gR==sd)&(gb==k)&(ge==q)); 
                if len(i)==0 or len(t)==0: continue
                t=t[r.integers(0,len(t),len(i))]; h=np.isfinite(cx[t]); d=np.hypot(cx[t],cy[t])*np.ones(len(i))+r.uniform(-4,4,len(i)); x,y=d*np.sin(np.radians(raw[i])),d*np.cos(np.radians(raw[i])); x=GX(np.nan_to_num(x))+r.uniform(-7.5,7.5,len(i)); y=GY(np.nan_to_num(y,nan=100.))+r.uniform(-7.5,7.5,len(i)); out[i]=np.where(h,np.degrees(np.arctan2(x,y)),raw[i])
    return out*s
