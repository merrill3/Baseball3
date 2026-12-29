# 7b2q6 part 2: MLB's man on second, rows in the reader's shape (after r24-07b2q4's mlb639.py and bunts.py, r24-07b2q/low623.py, codes641.py, fetch641.sh). mlb() is read by curve641.py.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib641 import *; import lib639,json; from codes641 import how
def leads():
    """feet off second at release, those who held, a runner's season over his clubs; and the league's middle runner by season"""
    o=[]
    for y in (2024,2025,2026): t=open('/root/w/lead/lead-%d-3B-Hold.html'%y).read(); o.append(pd.DataFrame(json.JSONDecoder().raw_decode(t[t.find('const data = [')+13:])[0]).assign(y=y))
    d=pd.concat(o); d['s']=pd.to_numeric(d.r_secondary_lead); d=d[d.s.notna()]; d['w']=d.n_init*d.s; g=d.groupby(['entity_id','y'])[['w','n_init']].sum(); return (g.w/g.n_init).rename('lead'),g.n_init
def mlb(seed=12):
    q=lib639.mlb(); q=q[(q.outs<2)&(q.d!='error')&q.occ.isin((2,6))].copy(); q['ab']=q.game_pk*1000+q.at_bat_number; l=pd.read_pickle('/root/w/lowc640.pkl').drop_duplicates('ab').set_index('ab'); r=np.random.default_rng(seed); n=len(q)
    h=q.ab.map(l.how).fillna(0).values; wx,wy=(q.hc_x-126)*2.375,(205-q.hc_y)*2.375; k=h>0; q['how']=h; q['wx']=np.where(k,q.ab.map(l.cx)+r.uniform(-7.5,7.5,n),wx); q['wy']=np.where(k,q.ab.map(l.cy)+r.uniform(-7.5,7.5,n),wy)
    V=pd.concat([pd.read_csv('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig').assign(y=y) for y in (2024,2025,2026)]).drop_duplicates(['player_id','y']).set_index(['player_id','y']).sprint_speed; at=lambda S,c:S.reindex(pd.MultiIndex.from_arrays([q[c],q.y])).values
    q['rb']=at(V,'batter'); q['rv']=at(V,'on_2b'); q['rl']=q.la; q['b']=(q.stand=='L')*1.; q['pos']=q.pos.astype(int); L,W=leads(); q['lead']=at(L,'on_2b'); q['nolead']=q['lead'].isna(); mid=L.groupby('y').median(); q['lead']=q['lead'].fillna(q.y.map(mid))+WALK
    q=q.merge(pd.read_pickle('/root/w/code641.pkl')[['game_pk','at_bat_number','ev']].rename(columns={'ev':'cd'}),on=['game_pk','at_bat_number'],how='left'); z=[how(e) if e==e else (None,'') for e in q.cd]; q['by3']=[a for a,_ in z]; q['hands']=[b for _,b in z]
    go=q.r2.isin(['up','out','over']); out=q.r2=='out'; ch=(q.events=='fielders_choice')&(q.r2=='up')&(q.occ==2); q['all']=np.where(out,3,np.where(ch,2,np.where(go,1,0)))
    q['k']=np.where(out&(q.by3=='fielder'),3,np.where(ch,2,np.where(go,1,0))); return q[q.r2!='oth'].reset_index(drop=True)   # k: only the infielder's own first play is a throw at him; all: 639's count
