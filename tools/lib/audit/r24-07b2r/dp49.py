# 7b2r (549), Part 2.9: the double play and the ground out, one reader for both games' pitch files (who stands where at the next at bat).   python3 -W ignore dp49.py [DIR/ARM ..]
import sys,glob,pandas as pd,numpy as np
C='game_pk at_bat_number pitch_number inning inning_topbot events on_1b on_2b on_3b outs_when_up launch_angle launch_speed home_team bunt batter hc_x hc_y stand game_date'.split()
def load(ps): d=pd.concat([pd.read_csv(p,sep='\t',usecols=lambda x:x in C,low_memory=False) for p in ps]).sort_values(['game_pk','at_bat_number','pitch_number']); return d
def frame(d):
    k=['game_pk','at_bat_number']; a=d.groupby(k).tail(1).copy(); f=d.groupby(k).head(1)[k+['inning','inning_topbot','on_1b','on_2b','on_3b','outs_when_up']].copy(); f['at_bat_number']-=1
    a['tot']=1; e=a.merge(f.rename(columns=dict(on_1b='n1',on_2b='n2',on_3b='n3',inning='ni',inning_topbot='nt',outs_when_up='no')),on=k,how='left'); e['same']=(e.ni==e.inning)&(e.nt==e.inning_topbot); return e
def show(n,e,G):
    e=e[(e.home_team!='COL')].reset_index(drop=True); b=pd.to_numeric(e.launch_angle,errors='coerce'); e=e[b.notna()&(pd.to_numeric(e.bunt,errors='coerce')!=1)].assign(la=b); g=e[(e.la<10)&e.on_1b.notna()&(e.outs_when_up<2)]; dp=g.events.isin(['grounded_into_double_play','double_play','triple_play'])
    a=e[e.events.isin(['grounded_into_double_play','double_play','sac_fly_double_play','triple_play'])]
    print('\n%s: double plays a team-game %.3f, on balls under 10 degrees %.3f; chances (a runner on first, under two out, under 10 degrees) %.2f a team-game; of 100 chances: double play %.1f | runner out at second only %.1f | batter out only %.1f | hit %.1f'%(n,len(a)/G,dp.sum()/G,len(g)/G,100*dp.mean(),*(100*g.events.isin(s).mean() for s in (['force_out','fielders_choice_out','fielders_choice'],['field_out'],['single','double','triple']))))
    print('  double plays of 100 by exit speed: '+' | '.join('%s: %.0f of %d'%(i,100*x.d.mean(),len(x)) for i,x in g.assign(d=dp).groupby(pd.cut(pd.to_numeric(g.launch_speed),[0,70,80,90,100,125]))))
    print('  second out only, of 100, the same: '+' | '.join('%.0f'%(100*x.events.isin(['force_out','fielders_choice_out','fielders_choice']).mean()) for i,x in g.groupby(pd.cut(pd.to_numeric(g.launch_speed),[0,70,80,90,100,125])))+'  batter only: '+' | '.join('%.0f'%(100*x.events.eq('field_out').mean()) for i,x in g.groupby(pd.cut(pd.to_numeric(g.launch_speed),[0,70,80,90,100,125]))))
    q=e[e.same&(e.la<10)&(e.outs_when_up<2)&e.events.isin(['field_out','fielders_choice','fielders_choice_out','force_out'])]
    x=q[q.on_2b.notna()&q.on_1b.isna()&q.on_3b.isna()]; print('  second alone, a ground out: to third %.1f of 100 (none out %.1f, one %.1f; %d)'%(100*(x.n3==x.on_2b).mean(),*(100*(y.n3==y.on_2b).mean() for _,y in x.groupby('outs_when_up')),len(x)))
    x=q[q.on_3b.notna()&~(q.on_1b.notna()&q.on_2b.notna())]; h=(x.n3==x.on_3b); print('  third, not forced, a ground out: still there %.1f of 100 (none out %.1f, one %.1f; %d)'%(100*h.mean(),*(100*(y.n3==y.on_3b).mean() for _,y in x.groupby('outs_when_up')),len(x)))
    x=q[q.on_1b.notna()&q.on_2b.isna()&q.events.eq('field_out')]; print('  first, the batter out at first: to second %.1f of 100 (%d)'%(100*(x.n2==x.on_1b).mean(),len(x)))
if __name__=='__main__':
    for y in ((2024,2025,2026) if len(sys.argv)<2 else ()): d=load(sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y))); e=frame(d); show('MLB %d'%y,e,2*e[e.home_team!='COL'].game_pk.nunique())
    for a in sys.argv[1:]: L=[frame(load(sorted(glob.glob(p+'/pitches-*')))) for p in sorted(glob.glob(a+'-1*')) if glob.glob(p+'/ok')]; show(a.split('/')[-1],pd.concat(L),2*sum(l.game_pk.nunique() for l in L))
