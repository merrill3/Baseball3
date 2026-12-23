import pandas as pd,glob,os
from concurrent.futures import ProcessPoolExecutor as P
def f(p):
    d=pd.read_csv(p,sep='\t',usecols=['game_date','pitch_type','description'])
    d['t']=d.pitch_type.replace({'KC':'CU'}); w=d.description.isin(['swinging_strike','swinging_strike_blocked','foul_tip','missed_bunt'])
    s=w|d.description.isin(['foul','hit_into_play','foul_bunt'])
    return pd.DataFrame({'y':d.game_date.str[:4],'t':d.t,'w':w,'s':s}).groupby(['y','t'])[['w','s']].sum().reset_index()
if __name__=='__main__':
    fs=[p for c in ('cache','cache-v3') for p in glob.glob(f'/root/b3-audit/{c}/pitches-20*.tsv.gz')]; print(len(fs))
    with P(4) as e: a=pd.concat(e.map(f,fs)).groupby(['y','t']).sum()
    print((a.w/a.s*100).unstack().reindex(columns=['FF','SI','FC','SL','ST','CU','CH','FS']).round(1))
