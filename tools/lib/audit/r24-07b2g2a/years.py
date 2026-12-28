# 7b2g2a: is MLB the same from year to year by the exit gate's own measure? every fair ball in Savant's files (bip, no bat filter) and the swings' file; and the arms against each year alone.   python3 -W ignore years.py
from g3 import *; import glob; EB=np.r_[0,40:121:5]; b=pd.concat([pd.read_csv(f,usecols=['game_date','game_pk','launch_speed','launch_angle','events','des','bat_speed'],low_memory=False) for f in glob.glob('/root/w/bip/bip-*.csv')]); b['y']=b.game_date.str[:4].astype(int); b=b[b.launch_speed.notna()&b.launch_angle.notna()&~b.des.fillna('').str.contains('bunt')]
S=fair(real((2024,2025,2026))); Q=[.1,.25,.5,.75,.9]
for nm,g in (('all balls in play, no bunts',{y:b[b.y==y].launch_speed for y in (2024,2025,2026)}),('  with a bat speed',{y:b[(b.y==y)&(b.bat_speed>=50)].launch_speed for y in (2024,2025,2026)}),('the swings\' file',{y:S[S.yr==y].ev for y in (2024,2025,2026)})):
    print(nm); [print('   %d n %d: %s 95 up %.1f'%(y,len(v),T(v.quantile(Q),'%.1f'),100*(v>=95).mean())) for y,v in g.items()]; print('   2024 v 2025 %.2f, 2025 v 2026 %.2f, 2024 v 2026 %.2f'%(wrong(g[2024],g[2025],EB),wrong(g[2025],g[2026],EB),wrong(g[2024],g[2026],EB)))
for y in (2024,2025,2026):
    m=S[S.yr==y]; print(y,'MLB kept sq %.1f, bat %.1f |'%(100*(m.kp>=.8).mean(),m.bat.median()),' '.join('%s %.2f'%(a,wrong(fair(played(a,range(104,108))).ev,m.ev,EB)) for a in ('g8a','jam','jampl')))
h=S[S.yr==2024]; g=h.game_pk.unique(); rg=np.random.default_rng(1); v=[]
for _ in range(20): k=set(rg.choice(g,len(g)//2,replace=False)); i=h.game_pk.isin(k); v.append(wrong(h[i].ev,h[~i].ev,EB))
print('luck alone, halves of 2024: %.2f'%np.mean(v))
