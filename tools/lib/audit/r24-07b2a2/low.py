# 7b2a2: the recipe for MLB's low balls with their directions put right (540a, 541a). No data here: it reads what r24-07b2f/fetch.sh (bip, oaa) and prep7.py (/root/w/m.pkl) made, and writes /root/w/lowc.pkl.   python3 -I -W ignore low.py
#   An infielder's out, error or infield hit (hit_location 3 to 6): Savant's tracked point (oaa-data), cells of 15 ft, x + 7, y - 6.5 in the cell's place. A hit an outfielder picks up, and the few balls the pitcher or catcher has (Savant doesn't track them): the written direction.
#   The join: season, month, the fielder himself, his spot, batter's side, home or away, hit, error, exit speed. how = 1: one play answers to one; 2: as many plays as balls on the key, dealt out at random (right for shares, not for one ball); 3: no answer, so the place of the joined ball most like it (same fielder's spot, side, hit or out, nearest written place). 0: written.
#   Columns: cx, cy the cell's middle (nan where written), p the direction as written, q the direction put right, one draw spread over its cell; both raw degrees, + toward right field. P, Q the same toward the pull side.
import pandas as pd,numpy as np,glob,json; from multiprocessing import Pool; from scipy.spatial import cKDTree
K=dict(year='y',api_game_date_month_mm='mo',target_mlb_id='id',target_id='pos',resp_bat_side='stand',is_hit_into_play_basehit='hit',is_hit_into_play_field_error='err',intercept_point_x='ix',intercept_point_y='iy',h_launch_speed='mph',is_home_fld='home')
C='game_pk at_bat_number game_date events des stand batter pitcher launch_speed launch_angle hc_x hc_y hit_location inning_topbot fielder_3 fielder_4 fielder_5 fielder_6'.split(); KEY='y mo id pos stand hit err mph home'.split()
def oaa(f): return pd.DataFrame([{K[k]:x.get(k) for k in K} for x in json.load(open(f)) if str(x.get('target_id')) in '3456' and x.get('intercept_direction_group')!='Back'])
def sea(f): return pd.read_csv(f,low_memory=False,usecols=C)
# Savant's points are cell middles already: x + 7 falls on 15 k, y - 6.5 on 15 k + .5. Never round them again.
def spread(cx,cy,seed=5): r=np.random.default_rng(seed); return np.degrees(np.arctan2(cx+r.uniform(-7.5,7.5,len(cx)),cy+r.uniform(-7.5,7.5,len(cx))))
if __name__=='__main__':
    with Pool(4) as P: a=pd.concat(P.map(oaa,sorted(glob.glob('/root/w/oaa/*.json')),chunksize=1),ignore_index=True); b=pd.concat(P.map(sea,sorted(glob.glob('/root/w/bip/bip-*.csv'))),ignore_index=True).drop_duplicates(['game_pk','at_bat_number'])
    for c in a.columns.difference(['stand']): a[c]=pd.to_numeric(a[c],errors='coerce')
    b=b[~b.des.fillna('').str.contains(r'\bbunt')&b.launch_speed.notna()&(b.launch_angle<16)&b.hc_x.notna()].copy(); b['y']=b.game_date.str[:4].astype(int); b['mo']=b.game_date.str[5:7].astype(int); b['hit']=b.events.isin(['single','double','triple','home_run'])*1; b['err']=b.events.eq('field_error')*1; b['mph']=np.floor(b.launch_speed+.5); b['home']=(b.inning_topbot=='Top')*1
    b['pos']=b.hit_location.fillna(0).astype(int); b['id']=0.; b['wx'],b['wy']=(b.hc_x-126)*2.375,(205-b.hc_y)*2.375; b['p']=np.degrees(np.arctan2(b.wx,b.wy)); b=b.reset_index(drop=True)
    for p in (3,4,5,6): i=b.pos==p; b.loc[i,'id']=b.loc[i,'fielder_%d'%p].astype(float)
    r=np.random.default_rng(3); t=b[b.pos.between(3,6)].copy(); t['i']=t.index; a=a.sample(frac=1,random_state=1); t=t.sample(frac=1,random_state=2)
    for d in (a,t): d['k']=d.groupby(KEY).cumcount(); d['m']=d.groupby(KEY).k.transform('size')
    j=t.merge(a[KEY+['k','m','ix','iy']],on=KEY+['k'],suffixes=('','_a')); j=j[j.m==j.m_a]; b['cx']=b['cy']=np.nan; b['how']=0
    b.loc[j.i.values,'cx']=j.ix.values+7; b.loc[j.i.values,'cy']=j.iy.values-6.5; b.loc[j.i.values,'how']=np.where(j.m.values==1,1,2)
    # a wrong pair: more than 25 degrees between its two places
    w=b.how.gt(0)&((b.p-np.degrees(np.arctan2(b.cx,b.cy))).abs()>25); print('pairs over 25 degrees apart, dropped: alone %.2f %%, dealt %.2f %%'%tuple(100*w[b.how==h].mean() for h in (1,2))); b.loc[w,['cx','cy']]=np.nan; b.loc[w,'how']=0
    for g,q in b[b.pos.between(3,6)].groupby(['pos','stand','hit']):
        A,B=q[q.how==1],q[q.how==0]
        if len(B): f=lambda d:np.c_[d.wx,d.wy,d.launch_speed/2,d.launch_angle]; k=cKDTree(f(A)).query(f(B),k=5)[1][np.arange(len(B)),r.integers(0,5,len(B))]; b.loc[B.index,'cx']=A.cx.values[k]; b.loc[B.index,'cy']=A.cy.values[k]; b.loc[B.index,'how']=3
    b['q']=np.where(b.cx.notna(),spread(b.cx.values,b.cy.values),b.p); s=np.where(b.stand=='R',-1,1); b['P']=b.p*s; b['Q']=b.q*s
    m=pd.read_pickle('/root/w/m.pkl'); m=m[m.fair]; k=['game_pk','batter','pitcher','launch_speed','launch_angle','hc_x']; m=m.rename(columns=dict(ev='launch_speed',la='launch_angle')); 
    m=m.drop_duplicates(k,keep=False)[k+'ad aa ins z hin bat_speed release_speed'.split()]; b=b.merge(m,on=k,how='left').drop(columns=['des','k'],errors='ignore'); b['R']=b.stand=='R'; b['ev']=b.launch_speed; b['la']=b.launch_angle; b.to_pickle('/root/w/lowc.pkl')
    g=b[b.la<10]; print('low balls',len(g),g.groupby('y').size().to_dict(),'| with the bat read %.3f'%g.ad.notna().mean()); print(g.groupby(['pos','hit','how']).size().unstack(fill_value=0).to_string())
