# 606 (7b2h6b), 1: a third test of what Savant's distance is on a catch, from the man and not from the ball: Savant's outs-above-average plays give where the fielder was when he had it (whole feet). Outfielders' catches, matched to the ball file on season, month, fielder, batter's side, exit speed; only keys that are alone on both sides.   python3 -I -W ignore where.py
import json,glob,pandas as pd,numpy as np
R=[]
for f in sorted(glob.glob('/root/w/oaa/*.json')):
    for r in json.load(open(f)):
        if r['intercept_fielder_role_pos'] in (7,8,9) and str(r['is_hit_into_play_field_out'])=='1' and r['intercept_point_x'] is not None: R.append((int(r['year']),int(r['api_game_date_month_mm']),int(r['target_mlb_id']),r['resp_bat_side'],int(float(r['h_launch_speed'] or 0)),r['intercept_fielder_role_pos'],r['intercept_point_x'],r['intercept_point_y'],r['intercept_fielder_starting_position_x'],r['intercept_fielder_starting_position_y'],r['intercept_point_distance_for_fielder']))
a=pd.DataFrame(R,columns='y m who side ev pos ix iy sx sy ft'.split()); print('outfield outs in Savant\'s plays',len(a),a.pos.value_counts().to_dict())
L=[]
for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
    d=pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols='game_pk at_bat_number game_date game_type events type stand launch_speed launch_angle hc_x hc_y hit_distance_sc hit_location fielder_7 fielder_8 fielder_9'.split()); L.append(d[(d.type=='X')&(d.game_type=='R')&d.hit_location.isin([7,8,9])&d.events.isin(['field_out','sac_fly','double_play','sac_fly_double_play'])&d.launch_speed.notna()])
b=pd.concat(L).drop_duplicates(['game_pk','at_bat_number']); b['who']=np.select([b.hit_location==k for k in (7,8,9)],[b['fielder_%d'%k] for k in (7,8,9)]).astype(int); b['y']=b.game_date.str[:4].astype(int); b['m']=b.game_date.str[5:7].astype(int); print('outfield outs in the ball file',len(b))
for nm,g in (('rounded',lambda v:np.floor(v+.5)),('cut down',np.floor)):
    b['ev']=g(b.launch_speed).astype(int); k=['y','m','who','side','ev']; c=b.rename(columns={'stand':'side'}); u=a[~a.duplicated(k,keep=False)]; v=c[~c.duplicated(k,keep=False)]; j=u.merge(v,on=k); j['r']=np.hypot(j.ix,j.iy); j['plot']=2.375*np.hypot(j.hc_x-126,205-j.hc_y); j['g']=j.r-j.hit_distance_sc; j['da']=np.degrees(np.arctan2(j.ix,j.iy)-np.arctan2(j.hc_x-126,205-j.hc_y)); ok=(j.g.abs()<40)&(j.da.abs()<8); print('\nexit speed %s: pairs %d, sound %d (%.0f of 100)'%(nm,len(j),ok.sum(),100*ok.mean()))
    if nm=='rounded' or ok.mean()>best: best=ok.mean(); J=j[ok]
print('\nlaunch, catches, the man less the distance (ft, 25 50 75), the plotted spot less the distance, middle')
import sys; sys.path.insert(0,'/home/user/Baseball3/tools/lib/audit/r24-07b2h6'); from lib6 import *
q=pd.DataFrame(dict(ev=J.launch_speed.values,la=J.launch_angle.values.astype(float),p=np.clip(np.degrees(np.arctan2(J.hc_x-126,205-J.hc_y)).values*np.where(J.side=='R',-1,1),-45,45),L=(J.side=='L').values*1.,aa=4+.3*J.launch_angle.values,spinZ=0.,cutZ=0.,dragZ=0.,airZ=0.,elev=400.)); o=fly(q,'wh',parks=1); J=J.assign(sh=(o.r5-o.r).values)
for l,h in ((10,13),(14,17),(18,21),(22,25),(26,30),(31,36),(37,44),(45,60)): x=J[J.launch_angle.between(l,h)]; print('  %d-%d %6d  %s   %+5.1f | a catch 5 ft up would fall short by %.1f'%(l,h,len(x),T(x.g.quantile([.25,.5,.75]),'%+5.1f'),(x['plot']-x.hit_distance_sc).median(),x.sh.median()))
x=J[J.sh.notna()&J.launch_angle.between(10,60)]; X=np.c_[np.ones(len(x)),(x.hit_distance_sc-300)/100,((x.hit_distance_sc-300)/100)**2,x.sh]; be,*_=np.linalg.lstsq(X,x.g,rcond=None); e=x.g-X@be; print('for each foot a 5 ft catch falls short, the man stands %.2f (%.2f) nearer than the distance: 0 if the distance is the catch, 1 if it is the landing of a ball caught 5 ft up'%(be[3],e.std()*np.sqrt(np.linalg.inv(X.T@X)[3,3])))
xx=x.assign(ab=pd.cut(x.launch_angle,[9,17,25,60])); print('whole feet? the man\'s x steps',np.bincount(np.abs(a.ix)%10).tolist())
