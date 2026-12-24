import pandas as pd,numpy as np,glob
from concurrent.futures import ProcessPoolExecutor as P
def f(p): return pd.read_csv(p,sep='\t',usecols=['batter','stand','pitcher','pitch_type','release_speed','release_extension','arm_angle','release_pos_z','bat_speed','swing_length','attack_angle','swing_path_tilt','attack_direction','intercept_ball_minus_batter_pos_y_inches','launch_speed','description'])
if __name__=='__main__':
    with P(4) as e: d=pd.concat(e.map(f,glob.glob('/root/b3-audit/cache/pitches-202[56]*.tsv.gz')))
    q=d[d.bat_speed>=50].copy(); q['pull']=q.attack_direction*np.where(q.stand=='R',-1,1); h=q.groupby('batter').agg(n=('bat_speed','size'),bat=('bat_speed','mean'),len_=('swing_length','mean'),att=('attack_angle','mean'),tilt=('swing_path_tilt','mean'),pull=('pull','mean'),front=('intercept_ball_minus_batter_pos_y_inches','mean')); h=h[h.n>=400].drop(columns='n').astype(float); pc=h.rank(pct=True)*100
    for n,i in {'Machado':592518,'T.Hernandez':606192,'Muncy':571970,'Harper':547180,'Arraez':650333,'Judge':592450,'Freeman':518692,'Soto':665742}.items():
        if i in h.index: print(f'{n:12}',' '.join(f'{c} {h.loc[i,c]:.1f} ({pc.loc[i,c]:.0f})' for c in h))
    ff=d[d.pitch_type=='FF'].groupby('pitcher').release_speed.mean(); a=pd.concat([pd.read_csv(f'/tmp/claude-0/s/436410762147/scratchpad/mech/arm{y}.csv').assign(y=y) for y in [2025,2026]]); a['w']=a.n_pitches; g=a.groupby('pitcher').agg(name=('pitcher_name','first'),n=('n_pitches','sum'),slot=('ball_angle','mean'),sh=('shoulder_z','mean')); g['ext']=d.groupby('pitcher').release_extension.mean(); g['ff']=ff; g=g[g.n>=600]; r=g[['slot','sh','ext','ff']].astype(float); p=r.rank(pct=True)*100
    print(len(g),r.corr().round(2).to_string()); print(r.quantile([.1,.5,.9]).round(1).to_string())
    for k in ['Yamamoto, Y','Chapman, A','Skubal','Skenes','Webb, L','Sale','Rogers, Ty','deGrom','Gilbert, L','Glasnow']:
        for i,x in g[g.name.str.startswith(k)].iterrows(): print(f'{x["name"]:22}',' '.join(f'{c} {r.loc[i,c]:.1f} ({p.loc[i,c]:.0f})' for c in r))
