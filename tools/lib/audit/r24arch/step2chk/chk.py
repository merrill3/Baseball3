import pandas as pd,glob,numpy as np
from concurrent.futures import ProcessPoolExecutor as P
C=['game_pk','game_date','inning','inning_topbot','at_bat_number','pitch_number','pitcher','pitch_type','stand','p_throws','balls','strikes','on_2b','on_3b','on_1b','sz_top']
def f(a):
    c,y=a; d=pd.concat([pd.read_csv(p,sep='\t',usecols=C) for p in glob.glob(f'/root/b3-audit/{c}/pitches-{y}*.tsv.gz')])
    d=d[d.pitch_type.notna()&~d.pitch_type.isin(['PO','UN','FA','EP','KN','CS','SC'])]; d['t']=d.pitch_type.replace({'KC':'CU','SV':'CU','FO':'FS'})
    st=d.sort_values(['at_bat_number','pitch_number']).groupby(['game_pk','inning_topbot']).pitcher.first().reset_index(name='s'); d=d.merge(st); d['sp']=d.pitcher==d.s
    u=d.groupby(['pitcher','t']).size().unstack(fill_value=0); n=u.sum(axis=1); k=(u.div(n,axis=0)>=.03).sum(axis=1)[n>=300]; r=d.groupby('pitcher').sp.mean().reindex(k.index)>.5
    d['fb']=d.t.isin(['FF','SI','FC'])*100.; risp=d.on_2b.notna()|d.on_3b.notna(); emp=~risp&d.on_1b.isna(); d['c']=np.where(risp,1,np.where(emp,0,-1)); x=d[d.c>=0]
    g=x.groupby(['pitcher','stand','balls','strikes','c']).fb.agg(['mean','size']).unstack(); g=g.dropna(); w=1/(1/g['size'][0]+1/g['size'][1]); rd=((g['mean'][1]-g['mean'][0])*w).sum()/w.sum()
    own=u.div(n,axis=0).ge(.03); e=d[d.apply(lambda q:True,axis=1)] if 0 else d; ch=e[e.pitcher.isin(own.index[own.get('CH')])]; o=ch[ch.stand!=ch.p_throws]
    cell=lambda b,s:100*(o[(o.balls==b)&(o.strikes==s)].t=='CH').mean()
    return f"{y} SP {k[r].mean():.2f} (n {r.sum()}) RP {k[~r].mean():.2f} | games {d.game_pk.nunique()} | RISP fastballs {rd:+.2f} | CH opp of owners 0-0 {cell(0,0):.1f} 0-1 {cell(0,1):.1f} 0-2 {cell(0,2):.1f} all {100*(ch.t=='CH').mean():.1f} | sz_top {d.sz_top.mean():.2f} sd {d.sz_top.std():.3f}"
if __name__=='__main__':
    with P(3) as e: print('\n'.join(e.map(f,[('cache-v3',2021),('cache-v3',2022),('cache-v3',2023),('cache',2024),('cache',2025),('cache',2026)])))
