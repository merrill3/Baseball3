# 7b2g1b: MLB's pitches by count (ball, called strike, swing, hit by pitch), for told.py's strikeouts and walks.   python3 -I chain.py
import glob,pandas as pd
d=pd.concat([pd.read_csv(f,sep='\t',usecols=['game_date','description','balls','strikes'],low_memory=False) for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*.tsv.gz'))]); D=d.description
d['o']='swing'; d.loc[D.isin(['ball','blocked_ball','pitchout','automatic_ball']),'o']='ball'; d.loc[D.isin(['called_strike','automatic_strike']),'o']='called'; d.loc[D=='hit_by_pitch','o']='hbp'
d['yr']=d.game_date.astype(str).str[:4].astype(int); d=d[(d.balls<4)&(d.strikes<3)]; g=d.groupby(['yr','balls','strikes','o']).size().unstack().fillna(0); g.to_pickle('/root/w/chain.pkl'); print(D.value_counts().to_string()); print(g.to_string())
