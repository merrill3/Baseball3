# 7b2r (549), Part 2.9: double plays by the ball's launch, and who had the ones off a ball in the air.   python3 -W ignore dpkind.py
import glob,pandas as pd,dp49
def one(ps):
    d=dp49.load(ps); G=2*d.game_pk.nunique(); a=d.groupby(['game_pk','at_bat_number']).tail(1); a=a[a.events.isin(['grounded_into_double_play','double_play','sac_fly_double_play','triple_play'])]; return a.groupby(pd.cut(pd.to_numeric(a.launch_angle,errors='coerce'),[-90,10,20,30,90])).size()/G
f=lambda v:' | '.join('%s: %.3f'%(i,x) for i,x in v.items())
print('double plays a team-game by launch, MLB 2024 to 2026: '+f(one(sorted(glob.glob('/root/b3-audit/ruled/pitches-*')))))
print('ours, 104 to 107:                                      '+f(sum(one(sorted(glob.glob('/root/w/r9/t1-%d/pitches-*'%s))) for s in range(104,108))/4))
R=pd.read_pickle('/root/w9/m.pkl'); x=R[(R.la>=10)&R.events.isin(['double_play','sac_fly_double_play'])&(R.y>=2024)].drop_duplicates('ab'); print('MLB, 10 degrees up, who had it: infield %d, outfield %d'%((x.pos<7).sum(),(x.pos>=7).sum()))
