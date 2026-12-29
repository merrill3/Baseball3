# 7b2f9 (651): Savant's tracked plays (all seven fielders, any launch, bunts kept) joined to the pitch files through the BATTER (fetchb.sh): season, month, batter, side, home or away, hit, error, whole mph, and the listed fielder must be the man at that spot in the pitch file. Kept: a listed play and a ball that answer only to each other.
# Writes /root/w/bb.pkl (every ball in play, one row, no names) and /root/w/jb.pkl (the pairs).   python3 -I -W ignore join651.py
import json,glob,numpy as np,pandas as pd; from multiprocessing import Pool
K=dict(year='y',api_game_date_month_mm='mo',entity_id='batter',target_mlb_id='fid',target_id='pos',resp_bat_side='stand',is_hit_into_play_basehit='hit',is_hit_into_play_field_out='lout',is_hit_into_play_field_error='err',intercept_fielder_starting_position_x='sx',intercept_fielder_starting_position_y='sy',intercept_point_x='ix',intercept_point_y='iy',intercept_direction_group='way',intercept_point_distance_for_fielder='ft',h_launch_speed='mph',is_home_fld='home',adj_estimated_success_rate='esr',adj_intercept_fielder_role_x10='role')
def oaa(f): return pd.DataFrame([{K[k]:x.get(k) for k in K} for x in json.load(open(f))],columns=list(K.values()))
C='game_pk at_bat_number game_date events des stand batter pitcher p_throws launch_speed launch_angle hc_x hc_y hit_location inning_topbot home_team bb_type attack_direction attack_angle bat_speed plate_x plate_z release_speed on_1b on_2b on_3b outs_when_up strikes if_fielding_alignment'.split()+['fielder_%d'%p for p in range(2,10)]
def sea(f): d=pd.read_csv(f,low_memory=False); return d[[c for c in C if c in d]]
if __name__=='__main__':
    with Pool(4) as P: a=pd.concat(P.map(oaa,sorted(glob.glob('/root/w/oab/*.json')),chunksize=20),ignore_index=True); b=pd.concat(P.map(sea,sorted(glob.glob('/root/w/bip/bip-*.csv'))),ignore_index=True).drop_duplicates(['game_pk','at_bat_number'])
    for c in a.columns.difference(['stand','way']): a[c]=pd.to_numeric(a[c],errors='coerce')
    d=b.des.fillna(''); b['bunt']=d.str.contains(r'\bbunt'); b['defl']=d.str.contains('deflected'); b=b.drop(columns='des').reset_index(drop=True); b['y']=b.game_date.str[:4].astype(int); b['mo']=b.game_date.str[5:7].astype(int); b['hit']=b.events.isin(['single','double','triple','home_run'])*1; b['err']=b.events.eq('field_error')*1; b['mph']=np.floor(b.launch_speed+.5); b['home']=(b.inning_topbot=='Top')*1; b['pos_']=b.hit_location.fillna(0).astype(int); b['bases']=b.on_1b.notna()*1+b.on_2b.notna()*2+b.on_3b.notna()*4; b['ab']=b.game_pk*1000+b.at_bat_number; b['tie']=0
    KEY='y mo batter stand home hit err mph'.split(); a['i']=np.arange(len(a)); b['j']=np.arange(len(b)); L=[]
    for p in range(3,10): x=b[KEY+['j','fielder_%d'%p,'pos_']].rename(columns={'fielder_%d'%p:'fid'}); x['fid']=x.fid.astype(float); z=a[a.pos==p].copy(); z['fid']=z.fid.astype(float); L.append(z[KEY+['fid','i','pos']].merge(x,on=KEY+['fid']))
    m=pd.concat(L,ignore_index=True); nb=b.mph.notna().sum()
    m['ni']=m.groupby('i').j.transform('size'); m['nj']=m.groupby('j').i.transform('size'); one=m[(m.ni==1)&(m.nj==1)]
    # what is left: the fielder the pitch file names, where that alone settles it (outs and errors only)
    r=m[~m.i.isin(one.i)&~m.j.isin(one.j)&(m.hit==0)&(m.pos==m.pos_)].copy(); r['ni']=r.groupby('i').j.transform('size'); r['nj']=r.groupby('j').i.transform('size'); two=r[(r.ni==1)&(r.nj==1)]
    print('listed plays %d; with a ball on the key %.1f %%; alone %.1f %%; settled by the fielder named %.1f %%'%(len(a),100*m.i.nunique()/len(a),100*len(one)/len(a),100*len(two)/len(a)))
    J=pd.concat([one.assign(how=1),two.assign(how=2)]); q=a.set_index('i').loc[J.i.values].reset_index(); q['how']=J.how.values; q['j']=J.j.values
    e=b.set_index('j').loc[J.j.values].reset_index(drop=True); q=pd.concat([q.reset_index(drop=True),e[[c for c in e.columns if c not in q.columns]]],axis=1)
    q['tx'],q['ty']=q.ix+7,q.iy-6.5; q['stx'],q['sty']=q.sx+7,q.sy-6.5; q['wx'],q['wy']=(q.hc_x-126)*2.375,(205-q.hc_y)*2.375; dg=lambda x,y:np.degrees(np.arctan2(x,y)); q['tp'],q['wp'],q['ds']=dg(q.tx,q.ty),dg(q.wx,q.wy),dg(q.stx,q.sty); q['R']=q.stand=='R'
    q.to_pickle('/root/w/jb.pkl'); a['joined']=a.i.isin(J.i); a['onkey']=a.i.isin(m.i); a.to_pickle('/root/w/oab.pkl')
    b['wx'],b['wy']=(b.hc_x-126)*2.375,(205-b.hc_y)*2.375; b['wp']=dg(b.wx,b.wy); b=b.set_index('j'); c=pd.Series(q.pos.values,q.j.values); b['lpos']=c.reindex(b.index).fillna(0).astype(int); b['cand']=b.index.isin(m.j); b.to_pickle('/root/w/bb.pkl')
    print('balls in play %d, speed read %d; paired %d'%(len(b),nb,len(q)),q.groupby('y').size().to_dict())
