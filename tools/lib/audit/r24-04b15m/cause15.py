# What the launch part and the exit-speed part are made of, in MLB 2024-26.   SCR=.. python3 cause15.py
from lib15 import *
M=parts(mlb([2024,2025,2026])).dropna(subset=['bd','depth','aa','tilt']).copy(); M['top']=1.23*M.bat_speed+.23*.92*M.v; M['lost']=(1-M.ev/M.top).clip(-.1,.8); M['off']=(M.la-M.aa).clip(-60,60); M['bs']=(M.bat_speed-71)/10; M['tl']=(M.tilt-32)/10; M['offtl']=M.off*M.tl; M['e2']=M.ev.clip(60,110)/10-8.8
b0=['depth','inn']
print('EXIT SPEED OR HOW MUCH IS LOST? (depth and place in every line)'); show('launch, exit speed',M,b0+['lm','e']); show('launch, share lost',M,b0+['lm','lost']); show('launch, lost, bat speed',M,b0+['lm','lost','bs']); show('all three',M,b0+['lm','e','lost','bs'])
print('LAUNCH OR MEETING IT OFF CENTRE? off: launch less the bat\'s own upward angle'); show('launch',M,b0+['e','lm']); show('launch, attack angle',M,b0+['e','lm','aa']); show('off centre',M,b0+['e','off']); show('off centre x tilt',M,b0+['e','off','tl','offtl'])
q=M.copy(); X=np.c_[np.ones(len(q)),q[b0+['v9']].values.astype(float)]
print('SHAPES: what is left after depth, place, exit speed (and launch), by launch and by exit speed')
b,_,_,_=fit(q,b0+['e']); r=q.pull-b['one']-sum(b[c]*q[c] for c in b0+['e'])
for a,z in [(-90,-60),(-60,-40),(-40,-30),(-30,-20),(-20,-10),(-10,0),(0,10),(10,20),(20,30),(30,40),(40,50),(50,60),(60,70),(70,91)]:
    m=(q.la>=a)&(q.la<z); s=np.polyfit(q.depth[m],r[m]+b['depth']*q.depth[m],1)[0]; se=np.polyfit(q.e[m],r[m]+b['e']*q.e[m],1)[0]; f,_,sd,_=fit(q[m],b0+['e']); print('  launch %4d to %-4d left over %6.1f  | in this band: a degree an inch %.2f, a foot in %.1f, 10 mph %.1f; spread left %.1f'%(a,z,r[m].mean(),f['depth'],f['inn'],f['e'],sd))
b,_,_,_=fit(q,b0+['lm']); r=q.pull-b['one']-sum(b[c]*q[c] for c in b0+['lm'])
for n,x,B in (('exit speed',q.ev,[0,50,60,70,80,85,90,95,100,105,110,125]),('share lost',q.lost,[-.1,.03,.06,.1,.15,.2,.3,.4,.5,.8]),('depth',q.depth,[0,14,18,22,26,30,34,38,42,46,60])):
    print(n,'(mean left over after depth, place, launch; spread; and for launch under 10, 10 to 25, 25 to 50)')
    for a,z in zip(B[:-1],B[1:]): m=(x>=a)&(x<z); print('   %5.2f to %-6.2f %6.1f %5.1f  '%(a,z,r[m].mean(),r[m].std())+' '.join('%6.1f'%r[m&(q.la>=l)&(q.la<h)].mean() for l,h in ((-90,10),(10,25),(25,50)))+'  %d'%m.sum())
