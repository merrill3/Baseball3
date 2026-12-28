# 7b2r2 (550): the team-game totals again with Montreal's games out (sum7.py, whole.py and rows50.py keep them in).   python3 -W ignore nomtl50.py DIR "SEEDS" ARM ..
import sys,glob,pandas as pd,numpy as np; from multiprocessing import Pool
D=sys.argv[1]; S=sys.argv[2].split(); A=sys.argv[3:]; C='game_pk at_bat_number pitch_number inning_topbot home_team events foul bunt inplay post_bat_score launch_angle'.split()
def one(j):
    a,s=j; d=pd.concat([pd.read_csv(p,sep='\t',usecols=C,low_memory=False) for p in glob.glob('%s/%s-%s/pitches-*'%(D,a,s))]); n0=d.game_pk.nunique(); d=d[d.home_team!='MTL'].sort_values(['game_pk','at_bat_number','pitch_number']); g=2*d.game_pk.nunique(); pa=d.groupby(['game_pk','at_bat_number']).tail(1); e=pa.events.fillna(''); e=e[(e!='')&~e.str.contains('caught_steal|pickoff|stolen|wild|other_out|truncated|intent')]; n=lambda *x:e.isin(x).sum()/g
    q=d[(d.inplay==1)&(d.bunt!=1)]; f=((d.foul==1)&(d.bunt!=1)).sum(); lo=q[(q.launch_angle<10)&~q.events.isin(['home_run'])]
    return a,s,[d.groupby(['game_pk','inning_topbot']).post_bat_score.max().mean(),n('grounded_into_double_play','double_play','sac_fly_double_play','triple_play'),n('force_out','fielders_choice_out','fielders_choice'),n('sac_fly','sac_fly_double_play'),n('double'),n('triple'),n('home_run'),100*e.str.startswith('strikeout').mean(),100*e.eq('walk').mean(),100*f/(f+len(q)),100*lo.events.isin(['single','double','triple']).mean()],n0-g//2
with Pool(2) as P: W=P.map(one,[(a,s) for a in A for s in S])
print('Montreal out (%d games a season): runs, double plays, force outs, sac flies, doubles, triples, homers a team-game; strikeouts, walks of 100, fouls of balls touched, hits of 100 low balls; (error of the difference from %s)'%(W[0][3],A[0])); b=None
for a in A:
    V=np.array([w[2] for w in W if w[0]==a]); b=V if b is None else b; print('  %-6s %s%s'%(a,' '.join('%.3f'%x for x in V.mean(0)),'' if a==A[0] else ' | '+' '.join('%+.3f (%.3f)'%z for z in zip((V-b).mean(0),(V-b).std(0,ddof=1)/len(S)**.5))))
