# 7b2q: runs, outs, errors a team-game, hbq less hb15, 603 to 606.   python3 -W ignore runs.py > out/runs.txt
import pandas as pd,numpy as np,glob
D='/root/w/r623'; o={}
for a in ('hb15','hbq'):
    for s in (603,604,605,606):
        d=pd.concat([pd.read_csv(f,sep='\t',low_memory=False,usecols=lambda c:c in('game_pk','at_bat_number','events','bat_score','post_bat_score','inning_topbot')) for f in glob.glob('%s/%s-%d/pitches*'%(D,a,s))]); n=2*d.game_pk.nunique(); e=d[d.events.notna()]
        o[a,s]=dict(runs=(d.post_bat_score-d.bat_score).sum()/n if 'post_bat_score' in d else np.nan,pa=len(e)/n,**{k:(e.events==k).sum()/n for k in ('single','field_error','grounded_into_double_play','force_out','fielders_choice','field_out')})
o=pd.DataFrame(o).T
for k in o: a,b=o.loc['hb15'][k],o.loc['hbq'][k]; z=b-a; print('%-28s %.4f %.4f | %+.4f (%.4f)'%(k,a.mean(),b.mean(),z.mean(),z.std()/2))
