# MLB 2024-26: pitches to the other side by the pitcher's hand, over the same owners as part4 (every pitch of the eight types); K %, BB %. python3 -I mlbread.py CACHE
import sys,glob,pandas as pd,numpy as np
from concurrent.futures import ThreadPoolExecutor as P
T={'FF','SI','FC','SL','ST','CU','CH','FS','KC','SV','FO'}; X='caught_stealing|pickoff|stolen_base|wild_pitch|passed_ball|other_advance|runner_double_play|game_advisory|truncated_pa'
for y in (2024,2025,2026):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=['stand','p_throws','pitch_type','events']) for f in sorted(glob.glob(f'{sys.argv[1]}/pitches-{y}-*.tsv.gz'))])
    e=d.events.dropna().astype(str); e=e[(e!='')&~e.str.contains(X)]; n=len(e); f=lambda p:100*e.str.fullmatch(p).sum()/n
    q=d[d.pitch_type.isin(T)]; o=q.stand!=q.p_throws
    print(y,'PA',n,'K %.2f'%f('strikeout.*'),'BB with intentional %.2f'%f('walk|intent_walk'),'without %.2f'%f('walk'),'| other side: all %.2f, right-handers %.2f, left-handers %.2f; left-handers throw %.1f'%(100*o.mean(),100*o[q.p_throws=='R'].mean(),100*o[q.p_throws=='L'].mean(),100*(q.p_throws=='L').mean()),flush=True)
