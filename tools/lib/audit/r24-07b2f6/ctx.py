# 7b2f6 (567): what the count, score and hands were, by time up: /root/w/ctx.pkl. And (LIST) which hitters' positioning pages to fetch: /root/w/hplist.   python3 -I ctx.py [LIST]
import sys,glob,pandas as pd
fs=sorted(glob.glob('/root/w/bip/bip-*.csv'))
if 'LIST' in sys.argv:
    d=pd.concat([pd.read_csv(f,usecols=['batter','stand','game_date']) for f in fs]); d['y']=d.game_date.str[:4]; g=d.groupby(['y','batter','stand']).size(); open('/root/w/hplist','w').write('\n'.join('%s %d %s'%k for k in g[g>=200].index)+'\n')
else:
    x=pd.concat([pd.read_csv(f,low_memory=False,usecols=['game_pk','at_bat_number','p_throws','balls','strikes','if_fielding_alignment','inning','fld_score','bat_score','pitcher']) for f in fs]).drop_duplicates(['game_pk','at_bat_number']); x['ab']=x.game_pk*1000+x.at_bat_number; x.to_pickle('/root/w/ctx.pkl')
