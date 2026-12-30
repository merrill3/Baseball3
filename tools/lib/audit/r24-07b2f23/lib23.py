# 7b2f23 (692): shared: MLB's balls in play under launch 10 with who had them and the batter's season seconds to first; ours (t5) from rec21.js's rows. Counts only.
import os,sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2f15')
from read15 import *
Y=(2024,2025,2026); N4=((3,'first'),(4,'second'),(5,'third'),(6,'short')); N6=((1,'pitcher'),(2,'catcher'))+N4
def mlb23():
    p='/root/w/mlb23.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    Q={}
    for y in Y:
        for r in csv.DictReader(open('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig')):
            if r['hp_to_1b']: Q[y,int(r['player_id'])]=float(r['hp_to_1b'])
    L=[]
    for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
        d=pd.read_csv(f,encoding='utf-8-sig',usecols='launch_angle launch_speed hit_location des home_team game_year batter events stand on_1b on_2b on_3b outs_when_up hc_x hc_y'.split()); d=d[d.launch_angle.notna()&d.launch_speed.notna()&(d.launch_angle<20)&~d.des.fillna('').str.lower().str.contains('bunt')&(d.home_team!='COL')]
        L.append(pd.DataFrame(dict(ev=d.launch_speed,la=d.launch_angle,man=d.hit_location.fillna(0).astype(int),y=d.game_year,h2f=[Q.get((a,b),np.nan) for a,b in zip(d.game_year,d.batter)],e=d.events,hit=d.events.isin(['single','double','triple']),err=d.events=='field_error',L=(d.stand=='L')*1,on1=d.on_1b.notna(),only1=d.on_1b.notna()&d.on_2b.isna()&d.on_3b.isna(),outs=d.outs_when_up,x=(d.hc_x-126)*2.375,z=(205-d.hc_y)*2.375)))
    m=pd.concat(L,ignore_index=True); m.to_pickle(p); return m
def us(arm='t5'):
    o=ours(arm); q=pd.concat([pd.DataFrame(np.fromfile('/root/w/s15/%s-%d.f32.q'%(arm,s),'f4').reshape(-1,40)[:,:15].astype(float),columns='qev qla qL px qcode who6 past6 inf mx my mt ox oy ot side'.split()) for s in SEEDS],ignore_index=True)
    assert len(q)==len(o) and np.allclose(q.qev,o.ev),(len(q),len(o)); return pd.concat([o,q],axis=1)
def yr(f,d,S=None):   # per year (or season): mean of years, its error, the years
    v=[f(d[d.y==y]) for y in sorted(d.y.unique())]; return np.mean(v),np.std(v,ddof=1)/np.sqrt(len(v)),v
