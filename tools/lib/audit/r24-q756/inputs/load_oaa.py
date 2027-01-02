# my own reader of Savant's tracked infield plays (the oaa files). Counts only.
import json,glob,os,numpy as np,pandas as pd,collections
rows=[]
for f in sorted(glob.glob('/root/w/oaa/*.json')):
    for x in json.load(open(f)):
        rows.append((x.get('year'),x.get('api_game_date_month_mm'),x.get('target_mlb_id'),x.get('target_id'),x.get('intercept_fielder_role_pos'),x.get('resp_bat_side'),
            x.get('is_hit_into_play_basehit'),x.get('is_hit_into_play_field_out'),x.get('is_hit_into_play_field_error'),
            x.get('intercept_fielder_starting_position_x'),x.get('intercept_fielder_starting_position_y'),x.get('intercept_point_x'),x.get('intercept_point_y'),
            x.get('intercept_direction_group'),x.get('intercept_point_distance_for_fielder'),x.get('h_launch_speed'),x.get('is_home_fld'),x.get('adj_estimated_success_rate'),x.get('fld_team_id'),os.path.basename(f)[:-5]))
a=pd.DataFrame(rows,columns='y mo id pos role stand hit out err sx sy ix iy way ft mph home sr team file'.split())
for c in 'y mo id pos role hit out err sx sy ix iy ft mph home sr team'.split(): a[c]=pd.to_numeric(a[c],errors='coerce')
print('tracked rows',len(a),'by year',a.groupby('y').size().to_dict())
print('target_id (pos) counts',a.pos.value_counts().sort_index().to_dict())
print('role counts',a.role.value_counts().sort_index().to_dict())
print('pos==role share %.3f'%(a.pos==a.role).mean())
print('result classes (hit,out,err):',a.groupby(['hit','out','err']).size().to_dict())
print('way:',a.way.fillna('None').value_counts().to_dict())
print('mph missing',a.mph.isna().sum(),'| mph integer share %.3f'%((a.mph.dropna()%1)==0).mean())
print('file team == team field share %.3f'%(a.file.str[5:].astype(int)==a.team).mean(), '| file year==y %.3f'%(a.file.str[:4].astype(int)==a.y).mean())
print('distinct sx values',sorted(a.sx.dropna().unique().astype(int).tolist()))
print('distinct sy values',sorted(a.sy.dropna().unique().astype(int).tolist()))
print('distinct ix values (first 30)',sorted(a.ix.dropna().unique().astype(int).tolist())[:40])
print('distinct iy values (first 30)',sorted(a.iy.dropna().unique().astype(int).tolist())[:40])
print('ft distinct count',a.ft.nunique(),'min max',a.ft.min(),a.ft.max())
print('sr deciles',np.percentile(a.sr.dropna(),[0,10,25,50,75,90,100]).round(2))
print('dup rows on all fields',a.duplicated().sum())
a.to_pickle('/root/w/v756in/oaa_mine.pkl')
