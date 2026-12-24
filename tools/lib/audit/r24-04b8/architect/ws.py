import pandas as pd,glob,sys
for y in range(2021,2026):
    F=sorted(glob.glob(f'/tmp/claude-0/s/436410762147/scratchpad/cnt/pitches-{y}-*'))
    if y==2021: print(list(pd.read_csv(F[0],sep='\t',nrows=1).columns)[:60])
    h=pd.read_csv(F[0],sep='\t',nrows=1).columns
    use=[c for c in('pitcher','events','game_type','des','stand') if c in h]
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=use,low_memory=False) for f in F])
    if 'game_type' in d: d=d[d.game_type=='R']
    d=d[d.events.notna()&(d.events!='')]
    no=d.events.isin(['intent_walk','truncated_pa']); d=d[~no]
    # leave out steals, pickoffs, wild pitches ending innings
    d=d[~d.events.str.contains('caught_stealing|pickoff|stolen|wild_pitch|passed_ball|other_out|runner|game_advisory|ejection')]
    g=d.groupby('pitcher').events.agg(n='size',w=lambda s:(s=='walk').sum())
    for lo in (100,250):
        q=g[g.n>=lo]; p=q.w/q.n; print(y,lo,len(q),'BB %.2f'%(100*g.w.sum()/g.n.sum()),'spread %.2f'%(100*max(0,p.var(ddof=0)-(p*(1-p)/q.n).mean())**.5))
