# MLB 2025 balls in play with bat tracking: whole spreads by pitch type and height (state.md 509a).   python3 -I bytype.py DIR   (DIR/des/bip-*.csv, Savant's search with every column; writes DIR/ctx.pkl)
import pandas as pd,numpy as np,glob,sys
S=sys.argv[1]; U='pitch_type release_speed launch_speed launch_angle hc_x hc_y stand des plate_x plate_z bat_speed swing_length miss_distance attack_angle attack_direction swing_path_tilt intercept_ball_minus_batter_pos_y_inches intercept_ball_minus_batter_pos_x_inches strikes balls bb_type'.split()
d=pd.concat([pd.read_csv(f,usecols=U) for f in glob.glob(S+'/des/bip-*.csv')]); d=d[~d.des.fillna('').str.contains('bunt')].dropna(subset=['launch_speed','launch_angle']).drop(columns='des')
d['t']=d.pitch_type.replace({'KC':'CU'}); d['cy']=d.intercept_ball_minus_batter_pos_y_inches; d['cx']=d.intercept_ball_minus_batter_pos_x_inches; a=np.degrees(np.arctan2(d.hc_x-126.0,205.0-d.hc_y)); d['pull']=np.where(d.stand=='L',a,-a)
d.to_pickle(S+'/ctx.pkl'); T='FF SI FC SL ST CU CH FS'.split(); P=[10,25,50,75,90]; q=lambda x,p=P,f='%.0f':'/'.join(f%v for v in np.nanpercentile(x,p)) if len(x) else '-'
print('balls in play',len(d),{c:round(d[c].notna().mean(),3) for c in('bat_speed','attack_angle','attack_direction','swing_path_tilt','cy','cx','miss_distance')})
print('type n mph | exit 10..90 | mean, 95+, <60 | launch 10..90 | bat speed 10..90 | attack angle | tilt | depth y | exit/ (maximum possible)')
d['sq']=d.launch_speed/(1.23*d.bat_speed+.23*d.release_speed*.92)
for t in T:
    x=d[d.t==t]; print(t,len(x),'%.1f'%x.release_speed.mean(),'|',q(x.launch_speed),'|%.1f %.1f %.1f'%(x.launch_speed.mean(),100*(x.launch_speed>=95).mean(),100*(x.launch_speed<60).mean()),'|',q(x.launch_angle),'|',q(x.bat_speed),'%.1f'%x.bat_speed.mean(),'|',q(x.attack_angle),'|%.1f'%x.swing_path_tilt.mean(),'|',q(x.cy),'|',q(x.sq,f='%.2f'))
print('height: type band n | launch | 50+ | attack | tilt | bat | depth | speed')
for t in('CU','FF','CH'):
    for u,v in zip([1.5,2,2.5,2.9,3.2],[2,2.5,2.9,3.2,4.2]):
        x=d[(d.t==t)&(d.plate_z>=u)&(d.plate_z<v)&(d.plate_x.abs()<.9)]; print(t,u,v,len(x),'|',q(x.launch_angle),'|%.1f'%(100*(x.launch_angle>=50).mean()),'|',q(x.attack_angle),'|%.1f'%x.swing_path_tilt.mean(),'|%.1f'%x.bat_speed.mean(),'|%.1f'%x.cy.mean(),'|%.1f'%x.release_speed.mean(),'2 strikes %.2f'%(x.strikes==2).mean())
