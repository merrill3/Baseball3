import pandas as pd,numpy as np
S='/tmp/claude-0/s/989164368611/scratchpad'; b=pd.read_pickle(S+'/m/bip.pkl').rename(columns={'game_pk':'pk'}); r=pd.read_pickle(S+'/m/range.pkl')
b=b.rename(columns={'game_pk':'pk'}); b=b.dropna(subset=['hc_x','launch_angle','launch_speed','hit_distance_sc']); b['of']=b.hit_location
m=r.merge(b,on='pk'); 
# same fielder id at position and near place
fid=np.select([m.pos==7,m.pos==8,m.pos==9],[m.fielder_7,m.fielder_8,m.fielder_9]); m=m[fid==m.id]
x=2.375*(m.hc_x-126);y=2.375*(205-m.hc_y); lx,ly=m.lx,m.ly; isout=m.events.isin(['field_out','sac_fly','double_play','sac_fly_double_play'])
m['gap']=np.hypot(x-lx,y-ly); m['dr']=np.hypot(lx,ly)-m.hit_distance_sc
m=m[(m.gap<25)&(isout==(m.out==1))&(m.dr.abs()<14)&m.launch_angle.between(5,65)]
m=m[m.groupby('play').play.transform('size')==1]; m=m[m.groupby(['pk','at_bat_number']).play.transform('size')==1]
print(len(m)); m.to_pickle(S+'/m/match.pkl')
# crude vacuum-ish hang: v sin / g*2 for scale
h=2*m.launch_speed*1.4667*np.sin(np.radians(m.launch_angle))/32.17; print(pd.DataFrame(dict(t=m.t,h=h)).describe().round(2).to_string())
q=m.assign(h=h,L=pd.cut(m.launch_angle,[5,10,15,20,25,30,40,50,65])); q['dt']=q.t-q.h; print(q.groupby('L',observed=False)[['t','h','dt']].median().round(2).to_string())
m[['launch_speed','launch_angle']].assign(p=m.pull,aa=9.,L=(m.stand=='L').astype(float)).values.astype('<f4').tofile(S+'/match.f32')
