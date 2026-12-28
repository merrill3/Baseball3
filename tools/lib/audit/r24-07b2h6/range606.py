# 612, 0: Savant's every chance of every outfielder with its time (player-services/range): /root/w/range/YEAR-ID.json.   python3 -I range606.py ids | (cd /root/w/range; xargs -P4 -n1 sh -c '...')   then   python3 -I range606.py join -> /root/w/h6/time.pkl
import sys,glob,os,json,pandas as pd,numpy as np
C='game_pk at_bat_number game_date game_type events type stand home_team launch_speed launch_angle hc_x hc_y hit_distance_sc hit_location release_speed release_extension attack_angle fielder_7 fielder_8 fielder_9 batter des'.split()
b=pd.concat([pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=C) for f in sorted(glob.glob('/root/w/bip/bip-*.csv'))]).drop_duplicates(['game_pk','at_bat_number']); b=b[(b.type=='X')&(b.game_type=='R')&~b.des.fillna('').str.contains(r'\bbunt')]; b['y']=b.game_date.str[:4].astype(int)
if sys.argv[1]=='ids':
    s={(y,int(i)) for k in '789' for y,i in zip(b.y,b['fielder_'+k]) if i==i}; print('\n'.join('%d-%d'%x for x in sorted(s))); sys.exit()
o=[]
for f in sorted(glob.glob('/root/w/range/*.json')):
    for x in json.load(open(f)): o.append((x['game_pk'],x['play_id'],x['player_id'],x['pos'],x['distance'],x['opportunity_time'],x['out'],x['wall'],x['back'],x['landing_pos_x_10'],x['landing_pos_y_10'],x['player_avg_norm_start_pos_x_10'],x['player_avg_norm_start_pos_y_10'],x['catch_rate']))
r=pd.DataFrame(o,columns='pk play id pos d t out wall back lx ly sx sy cp'.split()); 
for c in r.columns.drop('play'): r[c]=pd.to_numeric(r[c],errors='coerce')
r=r.drop_duplicates('play'); print('chances',len(r),'time given',r.t.notna().sum(),'steps of .1:',(np.abs(r.t*10-(r.t*10).round())<1e-6).mean(),'caught',r.out.mean(),'chance 0 among drops',(r.cp[r.out==0]<=.01).mean())
b=b.dropna(subset=['hc_x','launch_angle','launch_speed','hit_distance_sc','release_speed']); b=b[b.launch_angle.between(8,62)&(b.events!='home_run')].copy(); b['isout']=b.events.isin(['field_out','sac_fly','double_play','sac_fly_double_play','fielders_choice_out']); an=np.arctan2(b.hc_x-126,205-b.hc_y); b['x']=b.hit_distance_sc*np.sin(an); b['yy']=b.hit_distance_sc*np.cos(an)
m=pd.concat([r[r.pos==k].merge(b.assign(id=b['fielder_%d'%k]),left_on=['pk','id'],right_on=['game_pk','id']) for k in (7,8,9)]); m=m[m.isout==(m.out==1)]; m['gap']=np.hypot(m.x-m.lx,m.yy-m.ly); near=m[m.gap<16]; near=near[near.groupby('play').play.transform('size')==1]; near=near[near.groupby(['game_pk','at_bat_number']).play.transform('size')==1]
print('joined',len(near),'of',len(r),'| landing marks less the distance, ft',(np.hypot(near.lx,near.ly)-near.hit_distance_sc).groupby(near.out).describe().round(2).to_string()); near.drop(columns=['des']).to_pickle('/root/w/h6/time.pkl'); print(near.groupby(['y','out']).size().to_string())
al=b[b.hit_distance_sc>150]; al=al.merge(near[['game_pk','at_bat_number','play']],how='left',on=['game_pk','at_bat_number']); al['L']=pd.cut(al.launch_angle,[7,12,16,20,25,30,35,40,50,62]); print('share of balls over 150 ft that are on the list, by launch, drops and outs\n',al.play.notna().groupby([al.isout,al.L]).mean().unstack().round(2).to_string())
