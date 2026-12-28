# 7b2r5c part 6: why ours has fewer flies with a man on third, under two out: fewer balls in play there, or fewer flies among them?   python3 -W ignore few.py > out/few.txt
from lean import *
import glob
m=pd.read_pickle('/root/w9/m.pkl'); m=m[m.home_team!='COL']; g=2*m.game_pk.nunique(); b=m.drop_duplicates('ab'); b=b[~b.bunt]; b=b.assign(o3=b.on_3b.notna(),o2=b.on_2b.notna(),of=b.events.isin(['field_out','sac_fly','sac_fly_double_play','double_play'])&(b.pos>=7))
C=['game_pk','events','type','on_1b','on_2b','on_3b','outs_when_up','launch_angle','launch_speed','home_team','des']; f=glob.glob(DIR+'/a5-549/*.tsv.gz'); H=pd.read_csv(f[0],sep='\t',nrows=2); C=[c for c in C if c in H]; u=pd.concat([pd.read_csv(x,sep='\t',usecols=C,low_memory=False).assign(s=s) for s in S6 for x in glob.glob(DIR+'/a5-%d/*.tsv.gz'%s)]); gu=2*u.groupby('s').game_pk.nunique().sum()
A=u[u.events.notna()]; w=A[A.launch_angle.notna()&A.launch_speed.notna()]; w=w.assign(outs=w.outs_when_up,o3=w.on_3b.notna(),o2=w.on_2b.notna(),of=w.events.isin(['field_out','sac_fly','sac_fly_double_play','double_play'])&False,la=w.launch_angle)
for n,d,G,F in (('MLB',b,g,.3199),('ours',w,gu,.2933)):   # F: flies a team-game, from out/mix.txt
    x=d[d.o3&(d.outs<2)]; print('%-5s balls in play a team-game %.2f; with a man on third under two out %.4f (a man on second too: %.0f of 100; launch over 20: %.1f of 100); an outfielder catches %.4f a team-game, %.1f of 100 of them'%(n,len(d)/G,len(x)/G,100*x.o2.mean(),100*(x.la>20).mean(),F,100*F/(len(x)/G)))
