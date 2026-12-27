# 7b2a: every ball MLB's bats touched, 2024 to 2026, fair and foul (no bunts), with the bat's readings, as one table.   python3 -I prep7.py OUT.pkl [SEASON_DIR ..]   (season folders: ours, same columns where we have them)
import pandas as pd,numpy as np,glob,sys,os; from multiprocessing import Pool
N='game_pk batter pitcher launch_speed launch_angle hc_x hc_y spray inplay foul whiff bunt attack_direction attack_angle swing_path_tilt plate_x plate_z bat_speed release_speed haa vaa hit_distance_sc on_1b on_2b on_3b outs_when_up strikes balls intercept_ball_minus_batter_pos_y_inches intercept_ball_minus_batter_pos_x_inches miss_distance swing_length'.split(); C='events stand p_throws pitch_type home_team inning_topbot description'.split()
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in N+C,low_memory=False)
    if not len(d): return None
    for c in N: d[c]=pd.to_numeric(d[c],errors='coerce').astype('f8') if c in d else np.nan
    d=d[((d.inplay==1)|(d.foul==1))&(d.bunt!=1)].copy(); d['y']=int(os.path.basename(p).split('-')[1]); d['src']=os.path.basename(os.path.dirname(p)); L=np.where(d.stand=='R',-1.,1.)
    r=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y)); r=np.where(d.spray.notna(),d.spray,r); d['p']=r*L; d['ad']=-d.attack_direction; d['aa']=d.attack_angle; d['tl']=d.swing_path_tilt; d['ins']=d.plate_x*L; d['z']=d.plate_z; d['la']=d.launch_angle; d['ev']=d.launch_speed; d['fair']=d.inplay==1; d['hin']=d.haa*L
    d['far']=2.375*np.hypot(d.hc_x-126,205-d.hc_y); d['R']=d.stand=='R'; d['same']=d.stand==d.p_throws; d['top']=d.inning_topbot.astype(str).str.lower().str.startswith('top'); return d.drop(columns=['attack_direction','attack_angle','swing_path_tilt','plate_x','plate_z','launch_angle','launch_speed','inplay','bunt','spray'])
if __name__=='__main__':
    F=[p for x in (sys.argv[2:] or ['/root/b3-audit/ruled']) for p in sorted(glob.glob(x+'/pitches-202[4-9]-*'))]
    with Pool(4) as P: d=pd.concat([q for q in P.map(one,F,chunksize=1) if q is not None],ignore_index=True)
    d.to_pickle(sys.argv[1]); print(len(d),'touched; fair',int(d.fair.sum()))
    g=d.groupby(['src','y','fair']); print(g.agg(n=('la','size'),la=('la',lambda x:x.notna().mean()),p=('p',lambda x:x.notna().mean()),ad=('ad',lambda x:x.notna().mean()),aa=('aa','mean'),adm=('ad','mean'),tl=('tl','mean'),bs=('bat_speed','mean'),iy=('intercept_ball_minus_batter_pos_y_inches','mean'),z=('z','mean')).round(3).to_string())
