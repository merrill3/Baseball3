# 7b2r4 (561): where the double plays went: on caught balls in the air, or on the ground; a team-game, c1 less c0.   python3 -W ignore dp61.py
import pandas as pd,glob
R={}
for a in ('c0','c1'):
    for s in (104,105,106,107):
        d=pd.concat([pd.read_csv(f,sep='\t',usecols=['game_pk','events','launch_angle'],low_memory=False) for f in glob.glob('/root/w/r61/%s-%d/*.gz'%(a,s))]); g=2*d.game_pk.nunique(); e=d[d.events.isin(['double_play','grounded_into_double_play'])]; R[(a,s)]=dict(ground=(e.launch_angle<10).sum()/g,air=(e.launch_angle>=10).sum()/g)
t=pd.DataFrame(R).T; d=t.loc['c1']-t.loc['c0']; print(t.groupby(level=0).mean().round(4).to_string()); print('c1 less c0: '+', '.join('%s %+.4f (%.4f)'%(c,d[c].mean(),d[c].std()/2) for c in t))
# ground balls in play under two out with a man on first: how many a team-game, and double plays of 100, by who else is on; and those with an out on the play
R=[]
for a in ('c0','c1'):
    for s in (104,105,106,107):
        d=pd.concat([pd.read_csv(f,sep='\t',usecols=['game_pk','events','launch_angle','on_1b','on_2b','on_3b','outs_when_up'],low_memory=False) for f in glob.glob('/root/w/r61/%s-%d/*.gz'%(a,s))]); g=2*d.game_pk.nunique(); d=d[(d.launch_angle<10)&d.events.notna()&d.on_1b.notna()&(d.outs_when_up<2)]; d['b']=d.on_2b.notna().map({True:'1st and 2nd',False:'1st'}).where(d.on_3b.isna(),'third too'); d['dp']=d.events.isin(['double_play','grounded_into_double_play'])*100; d['fo']=d.events.isin(['force_out','fielders_choice','fielders_choice_out'])*100; d['single']=(d.events=='single')*100
        R.append(d.groupby('b').agg(n=('dp','size'),dp=('dp','mean'),force=('fo','mean'),single=('single','mean')).assign(arm=a,s=s).assign(n=lambda x:x.n/g))
t=pd.concat(R).reset_index(); print(t.groupby(['b','arm'])[['n','dp','force','single']].mean().round(3).to_string())
