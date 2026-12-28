import glob,sys,pandas as pd,numpy as np
for n in sys.argv[1:]:
    d=pd.concat([pd.read_csv(f,sep='\t',low_memory=False) for f in sorted(glob.glob('/tmp/claude-0/s/436410762147/scratchpad/ec/%s/pitches-*.gz'%n))])
    e=d[d.events.notna()]; b=e[e.launch_angle.notna()&e.events.isin(['single','double','triple','home_run','field_out','force_out','grounded_into_double_play','double_play','field_error','fielders_choice','fielders_choice_out','sac_fly','sac_bunt','triple_play','sac_fly_double_play'])]
    low=b[b.launch_angle<10]; hit=low.events.isin(['single','double','triple','home_run']); g=d.game_pk.nunique()
    runs=(pd.to_numeric(e.post_bat_score,errors='coerce')-pd.to_numeric(e.bat_score,errors='coerce')).sum()/(2*g) if 'post_bat_score' in e else np.nan
    print('%-9s games %d | runs a team-game %.2f | hits of 100 low balls %.1f | low balls a game %.1f | singles %.2f doubles %.2f triples %.3f a team-game | double plays %.2f'%(n,g,runs,100*hit.mean(),len(low)/g,(e.events=='single').sum()/(2*g),(e.events=='double').sum()/(2*g),(e.events=='triple').sum()/(2*g),e.events.isin(['grounded_into_double_play','double_play']).sum()/(2*g)))
