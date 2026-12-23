# How many MLB pitchers own fastballs only (FF, SI, FC at 3 % or more of their pitches)? 2024-26, by role, 300+ pitches, the ownership line step 3 used.
import pandas as pd,glob
from concurrent.futures import ProcessPoolExecutor as P
def f(p): return pd.read_csv(p,sep='\t',usecols=['game_pk','inning_topbot','at_bat_number','pitch_number','pitcher','pitch_type'])
if __name__=='__main__':
    for y in (2024,2025,2026):
        with P(4) as e: d=pd.concat(e.map(f,glob.glob(f'/root/b3-audit/cache/pitches-{y}*.tsv.gz')))
        d=d.sort_values(['game_pk','at_bat_number','pitch_number']); s=d.groupby(['game_pk','inning_topbot']).pitcher.first().rename('s').reset_index(); d=d.merge(s); d['sp']=d.pitcher==d.s; d=d[d.pitch_type.notna()]
        t=d.groupby('pitcher').agg(n=('sp','size'),sp=('sp','mean')); u=d.groupby(['pitcher','pitch_type']).size().unstack(fill_value=0); u=u.div(u.sum(1),axis=0)>=.03; non=[c for c in u if c not in ('FF','SI','FC','FA')]
        t['only']=~u[non].any(axis=1); q=t[t.n>=300]; rp=q[q.sp<.5]; st=q[q.sp>=.5]
        print(y,'relievers',len(rp),'fastballs only',int(rp.only.sum()),f'{100*rp.only.mean():.1f} %','| starters',len(st),int(st.only.sum()))
