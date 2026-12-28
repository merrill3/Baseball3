# 7b2f3 (559): where MLB's outfielders start, play by play, from Savant's outs-above-average plays (2024 to 2026; whole feet): middle, spread and how both go with the ball's speed; beside ours (BALL.spots, BALL.spot.of 17 ft each way).   python3 -W ignore spots.py       writes /root/w/ofs.pkl
import json,glob,numpy as np,pandas as pd
R=[]
for f in sorted(glob.glob('/root/w/oaa/20*.json')):
    for d in json.load(open(f)):
        p=int(d.get('intercept_fielder_role_pos') or 0)
        if p<7: continue
        R.append((int(d['year']),p,d['fielder_role_display_name'],d['intercept_fielder_starting_position_x'],d['intercept_fielder_starting_position_y'],d['intercept_point_x'],d['intercept_point_y'],d['resp_bat_side'],int(d['is_hit_into_play_basehit'] or 0),d['adj_estimated_success_rate'],float(d['h_launch_speed'] or 'nan'),int(d['fld_team_id']),int(d['target_mlb_id']),int(d['is_home_fld'] or 0),int(d['api_game_date_month_mm'])))
d=pd.DataFrame(R,columns='y pos role sx sy ix iy side hit esr ev team id home mo'.split()).dropna(subset=['sx','sy']); d['r']=np.hypot(d.sx,d.sy); d['a']=np.degrees(np.arctan2(d.sx,d.sy)); d['ir']=np.hypot(d.ix,d.iy); d['ia']=np.degrees(np.arctan2(d.ix,d.iy)); d.to_pickle('/root/w/ofs.pkl')
OUR={('L',7):(291.5,-28.39),('L',8):(322.7,-1.67),('L',9):(300.9,26.27),('R',7):(302.5,-26.2),('R',8):(323,1.51),('R',9):(291.3,27.93)}
print(len(d),'plays;',d.groupby('y').size().to_dict(),'hits',int(d.hit.sum())); print(d.role.value_counts().head(8).to_dict())
P=[10,25,50,75,90]; q=lambda v:' '.join('%6.1f'%x for x in np.percentile(v,P))
for s in 'LR':
    for p in (7,8,9):
        e=d[(d.side==s)&(d.pos==p)]; r0,a0=OUR[s,p]; w=e.a-e.a.mean(); print('batter %s, pos %d n %5d | feet deep %s sd %4.1f (ours %.1f) | degrees %s sd %.2f = %4.1f ft (ours %.1f) | r of depth and degree %+.2f'%(s,p,len(e),q(e.r),e.r.std(),r0,q(e.a),e.a.std(),e.a.std()/57.3*e.r.mean(),a0,np.corrcoef(e.r,e.a)[0,1]))
g=d.groupby(['side','pos']); d['dr']=d.r-g.r.transform('mean'); d['da']=(d.a-g.a.transform('mean'))/57.3*d.r
print('\nspread each way, all: deep %.1f, across %.1f ft; same fielder and side and season: %.1f, %.1f'%(d.dr.std(),d.da.std(),*[(d[c]-d.groupby(['id','side','pos','y'])[c].transform('mean')).std() for c in ('dr','da')]))
print('deep less the average, by exit speed: '+' | '.join('%d-%d %+.1f (%.1f) %d'%(a,b,x.mean(),x.std()/len(x)**.5,len(x)) for a,b in ((50,75),(75,85),(85,90),(90,95),(95,100),(100,105),(105,125)) for x in [d.dr[(d.ev>=a)&(d.ev<b)]]))
print('across less the average, toward where the ball went (degrees the ball is off his average spot): '+' | '.join('%d-%d %+.1f (%.1f) %d'%(a,b,x.mean(),x.std()/len(x)**.5,len(x)) for a,b in ((-30,-15),(-15,-8),(-8,-3),(-3,3),(3,8),(8,15),(15,30)) for x in [d.da[((d.ia-g.a.transform('mean'))>=a)&((d.ia-g.a.transform('mean'))<b)]]))
