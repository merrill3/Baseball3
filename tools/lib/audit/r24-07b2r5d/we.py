# 7b2r5d part 3: the price of a try for home on a fly from the chance of winning: Baseball Savant's own win expectancy (bat_win_exp in its search files, the chance before the play; 2024 to 2026), a table by half, inning, score, bases and outs.   python3 -W ignore we.py  -> /root/w9/we.pkl
import pandas as pd,numpy as np,glob
C=['game_pk','at_bat_number','inning','inning_topbot','bat_score','fld_score','on_1b','on_2b','on_3b','outs_when_up','bat_win_exp','game_type']
f=sorted(glob.glob('/root/w/bip/bip-*.csv')); c=[x for x in C if x in pd.read_csv(f[0],nrows=1)]; d=pd.concat([pd.read_csv(x,usecols=c,low_memory=False) for x in f]).drop_duplicates(['game_pk','at_bat_number'])
d=d[d.bat_win_exp.notna()]; d['half']=(d.inning_topbot=='Bot')*1; d['inn']=d.inning.clip(upper=10); d['df']=(d.bat_score-d.fld_score).clip(-8,8); d['b']=d.on_1b.notna()*1+d.on_2b.notna()*2+d.on_3b.notna()*4; d['out']=d.outs_when_up
g=d.groupby(['half','inn','df','b','out']).bat_win_exp.agg(['median','std','size']); print(len(d),'plays',len(g),'states; spread inside a state, middle',round(g['std'][g['size']>4].median(),4)); g['median'].to_pickle('/root/w9/we.pkl')
