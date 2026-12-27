# 7b2f: Savant's infield plays one by one (oaa-data, /root/w/oaa/YEAR-TEAM.json) as one table, no names: /root/w/oaa.pkl.   python3 -I oaaprep.py
import json,glob,numpy as np,pandas as pd; from multiprocessing import Pool
K=dict(year='y',target_id='pos',fielder_role_display_name='role',intercept_fielder_starting_position_x='sx',intercept_fielder_starting_position_y='sy',intercept_point_x='ix',intercept_point_y='iy',intercept_direction_group='way',resp_bat_side='side',is_hit_into_play_basehit='hit',is_hit_into_play_field_out='out',is_hit_into_play_field_error='err',adj_estimated_success_rate='esr',intercept_point_distance_for_fielder='ft',h_launch_speed='ev',entity_id='id')
def one(f): return pd.DataFrame([{K[k]:x.get(k) for k in K} for x in json.load(open(f)) if str(x.get('target_id')) in '3456'])
if __name__=='__main__':
    with Pool(4) as P: d=pd.concat(P.map(one,sorted(glob.glob('/root/w/oaa/*.json')),chunksize=1),ignore_index=True)
    for c in 'y pos sx sy ix iy hit out err esr ft ev'.split(): d[c]=pd.to_numeric(d[c],errors='coerce')
    d.to_pickle('/root/w/oaa.pkl'); print(len(d),d.groupby('y').size().to_dict())
