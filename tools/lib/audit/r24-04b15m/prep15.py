# MLB's swings as one table a season, for step 4b15's first half.   python3 prep15.py CACHE OUT_DIR      CACHE: what r24-rule2/ruler.py writes. OUT_DIR/mlb-YEAR.pkl
# pull: + is the pull side, degrees, where the ball was fielded or landed (Savant's hit coordinates). inn: feet toward the batter. bd: the bat's direction at contact, raw (its sign is put right in lib15.py). depth: inches in front of the batter where bat and ball meet.
import sys,glob,numpy as np,pandas as pd; from multiprocessing import Pool
C,O=sys.argv[1:3]; W='game_pk stand p_throws batter pitcher pitch_type release_speed plate_x plate_z sz_top sz_bot launch_speed launch_angle hc_x hc_y hit_distance_sc bat_speed attack_angle attack_direction swing_path_tilt intercept_ball_minus_batter_pos_x_inches intercept_ball_minus_batter_pos_y_inches balls strikes swing whiff foul inplay bunt events bb_type outs_when_up on_1b description'.split()
TX=('stand','p_throws','pitch_type','events','bb_type','description')
def one(f):
    d=pd.read_csv(f,sep='\t',usecols=W,low_memory=False)
    for c in W:
        if c not in TX: d[c]=pd.to_numeric(d[c],errors='coerce').astype('float32' if c not in('batter','pitcher','game_pk') else float)
    d=d[(d.swing==1)&(d.bunt!=1)].copy(); s=np.where(d.stand=='R',-1,1); d['pull']=(s*np.degrees(np.arctan2(d.hc_x-125.42,198.27-d.hc_y))).astype('float32'); d['inn']=(-d.plate_x*np.where(d.stand=='R',1,-1)).astype('float32')
    d['yr']=int(f.split('pitches-')[1][:4]); d['mo']=int(f.split('pitches-')[1][5:7]); d['fb']=d.pitch_type.isin(['FF','SI','FC'])
    return d.rename(columns={'launch_speed':'ev','launch_angle':'la','release_speed':'v','attack_direction':'bd','attack_angle':'aa','swing_path_tilt':'tilt','intercept_ball_minus_batter_pos_x_inches':'dx','intercept_ball_minus_batter_pos_y_inches':'depth','plate_z':'z','hit_distance_sc':'dist','pitch_type':'t'}).drop(columns=['plate_x','hc_x','hc_y','swing','bunt'])
def year(y):
    d=pd.concat([one(f) for f in sorted(glob.glob(f'{C}/pitches-{y}-*.tsv.gz'))],ignore_index=True); d.to_pickle(f'{O}/mlb-{y}.pkl'); b=d[d.inplay==1]
    return y,len(d),len(b),'%.1f'%(100*d.bd.notna().mean()),[(st,'%.2f'%b[b.stand==st][['bd','pull']].corr().iloc[0,1],'%.1f'%b[b.stand==st].bd.mean()) for st in 'LR'],list(b.groupby('mo').apply(lambda q:round(q[q.stand=='L'][['bd','pull']].corr().iloc[0,1],2)))
if __name__=='__main__':
    with Pool(4) as P: [print(*r) for r in P.imap(year,range(2021,2027),chunksize=1)]
