# Fouls with no exit speed or launch in MLB's files: are hard fouls to the side among them?   SCR=.. python3 miss15.py
from lib15 import *; D=mlb([2024,2025,2026],False); F=D[(D.foul==1)&D.depth.notna()].copy(); C=D[(D.whiff!=1)&D.depth.notna()].copy(); F['no']=F.ev.isna()|F.la.isna()
print('fouls %d, no launch %.1f %%'%(len(F),100*F.no.mean())); 
for a,z in [(0,10),(10,14),(14,18),(18,22),(22,26),(26,30),(30,34),(34,38),(38,42),(42,46),(46,50),(50,56)]:
    q=F[(F.depth>=a)&(F.depth<z)]; c=C[(C.depth>=a)&(C.depth<z)]; print('  depth %d to %d: fouls %.0f %% of contact; without launch %.1f %% (%.1f %% of all contact); tracked fouls: 90+ mph %.0f %%, -10 to 35 degrees %.0f %%, both %.1f %%; fair both %.1f %%'%(a,z,100*len(q)/len(c),100*q.no.mean(),100*q.no.sum()/len(c),100*(q.ev[~q.no]>=90).mean(),100*q.la[~q.no].between(-10,35).mean(),100*((q.ev>=90)&q.la.between(-10,35))[~q.no].mean(),100*((c.ev>=90)&c.la.between(-10,35))[c.inplay==1].mean()))
print('by year',F.groupby('yr').no.mean().round(3).to_dict()); print('most common (exit speed, launch) among tracked fouls:',F[~F.no].groupby(['ev','la']).size().sort_values(ascending=False).head(12).to_dict())
b=D[(D.inplay==1)]; print('and among balls in play:',b.groupby(['ev','la']).size().sort_values(ascending=False).head(6).to_dict())
