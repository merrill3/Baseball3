# own reader of the Savant downloads: counts only, nothing saved
import numpy as np, pandas as pd, glob, sys
from multiprocessing import Pool
CB='game_pk game_year at_bat_number batter des stand home_team launch_speed launch_angle hc_x hc_y attack_angle attack_direction intercept_ball_minus_batter_pos_y_inches plate_x plate_z release_speed bat_speed'.split()
CFo=[c for c in CB if c not in ('des','hc_x','hc_y')]+['pitch_number','description']
def rb(f): return pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=CB)
def rf(f): return pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=CFo)
CUT=[17.8,24.0,28.4,32.9,39.6]; SC=[-.304,.168]
def get():
    with Pool(4) as P:
        b=pd.concat(P.map(rb,sorted(glob.glob('/root/w/bip/bip-*.csv'))),ignore_index=True).drop_duplicates(['game_pk','at_bat_number'])
        f=pd.concat(P.map(rf,sorted(glob.glob('/root/w/foul/foul-*.csv'))),ignore_index=True).drop_duplicates(['game_pk','at_bat_number','pitch_number'])
    b=b[~b.des.fillna('').str.lower().str.contains('bunt')].drop(columns=['des'])
    lab=f.description.value_counts(); f=f[f.home_team!='COL']; b=b[b.home_team!='COL']
    def mk(d,fair):
        s=np.where(d.stand=='R',-1.,1.)
        return pd.DataFrame(dict(y=d.game_year.values,who=d.batter.values,mph=d.release_speed.values,ins=d.plate_x.values*s,z=d.plate_z.values,bs=d.bat_speed.values,aa=d.attack_angle.values,ad=d.attack_direction.values,dep=d.intercept_ball_minus_batter_pos_y_inches.values,la=d.launch_angle.values,ev=d.launch_speed.values,fair=fair,
            hasp=(d.hc_x.notna()&d.hc_y.notna()).values if fair else True, lab=d.description.values if not fair else 'bip'))
    return mk(b,True),mk(f,False),lab
def boot(num,den,who,draws=200,seed=1):  # cluster bootstrap by batter of a ratio of sums
    c,ids=pd.factorize(who); B=len(ids); a=np.bincount(c,weights=num,minlength=B); n=np.bincount(c,weights=den,minlength=B); r=np.random.default_rng(seed)
    w=r.multinomial(B,np.ones(B)/B,draws); return 100*a.sum()/n.sum(), 100*((w@a)/(w@n)).std()
