# Balls fouled off to the side: MLB's fouls that carry a launch and an exit speed against ours sent past the lines.   SCR=.. python3 foul15.py ARM-SEED ..
from lib15 import *; from ours15 import ours,pitches
D=mlb([2024,2025,2026],False); D=D[D.whiff!=1]; f=D[D.foul==1]; print('MLB contacts %d, fouled %.1f %%; fouls with exit speed %.1f %%, with launch %.1f %%; a hit distance %.1f %%'%(len(D),100*(D.foul==1).mean(),100*f.ev.notna().mean(),100*f.la.notna().mean(),100*f.dist.notna().mean())); print(f.description.value_counts().head(5).to_dict())
print('MLB fouls by launch, %:',np.histogram(f.la.dropna(),[-91,-40,-20,0,10,25,35,50,70,91])[0]/f.la.notna().sum()*100//.1/10)
O=ours(sys.argv[1:],True); O['out']=O.pull.abs()>45; D=D[D.ev.notna()&D.la.notna()]
print('share fouled among balls of this launch (all contact MLB; ours only those past the lines, glancing fouls have no launch): MLB by exit speed | ours'); E=[(0,75),(75,90),(90,100),(100,125)]
print('%-14s'%''+' '.join('%12s'%f'{a}-{b}' for a,b in E)+'  | '+' '.join('%12s'%f'{a}-{b}' for a,b in E))
for a,z in [(-90,-40),(-40,-20),(-20,-5),(-5,5),(5,10),(10,18),(18,25),(25,32),(32,40),(40,50),(50,91)]:
    m=D[(D.la>=a)&(D.la<z)]; o=O[(O.la>=a)&(O.la<z)]; print('%4d to %-6d'%(a,z)+' '.join('%5.1f (%5d)'%(100*(q.foul==1).mean(),len(q)) for u,w in E for q in [m[(m.ev>=u)&(m.ev<w)]])+'  | '+' '.join('%5.1f p%4.1f'%(100*q.out.mean(),100*(q.pull>45).mean()) for u,w in E for q in [o[(o.ev>=u)&(o.ev<w)]]))
print('hard, low balls (95+ mph, -10 to 25 degrees): share fouled by place and by the bat\'s direction, MLB | ours by place')
m=D[(D.ev>=95)&(D.la>=-10)&(D.la<25)]; o=O[(O.ev>=95)&(O.la>=-10)&(O.la<25)]
for a,z in IB: q,w=m[(m.inn>=a)&(m.inn<z)],o[(o.inn>=a)&(o.inn<z)]; print('  place %4.1f to %-4.1f  %5.1f   %5.1f (pull side %.1f)'%(a,z,100*(q.foul==1).mean(),100*w.out.mean(),100*(w.pull>45).mean()))
for a,z in [(0,14),(14,20),(20,26),(26,32),(32,38),(38,44),(44,60)]: q,w=m[(m.depth>=a)&(m.depth<z)],o[(o.depth>=a)&(o.depth<z)]; print('  depth %4d to %-4d  %5.1f   %5.1f   n %d %d; fair mean pull %.1f %.1f'%(a,z,100*(q.foul==1).mean(),100*w.out.mean(),len(q),len(w),q.pull[q.inplay==1].mean(),w.pull[~w.out].mean()))
