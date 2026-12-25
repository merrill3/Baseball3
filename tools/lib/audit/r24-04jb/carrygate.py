# The flight's gate, in the engine: carry at 100 mph and 28 degrees and what a mile an hour is worth, by five sides; how far like balls land apart, by exit speed and side. MLB 2024 to 2026.   SCR=.. python3 carrygate.py COPY NAME=ARM.json ..      (the rise's own part is in the balls themselves, so it is in the spread)
from law import *; import subprocess
H=os.path.dirname(os.path.abspath(__file__)); d=data(); d=d[(d.ev>=88)&(d.ev<112)&(d.la>=20)&(d.la<40)]; F=d; d=d.sample(6000,random_state=8); C=['ev','la','pull','aa','out']; J=[]
for a in sys.argv[2:]:
    n,f=a.split('=')
    for i in range(2): b=f'{S}/cg{n}{i}'; d[C].iloc[i::2].values.astype('<f4').tofile(b); J.append((n,i,subprocess.Popen(['node',H+'/carry04jb.js',sys.argv[1],f,b,f'{S}/cg-{n}-{i}'])))
[j.wait() for *_,j in J]
W=lambda x:' | '.join('%.1f (%.2f)'%tuple(v) for v in x); m=at28(F,F.dist.values); print('feet (a mph): '+', '.join(x[0] for x in SIDE)); print('  %-6s'%'MLB',W(m)); v,l,s=d.ev-100,(d.la-28)/10,d.pull/30; X=np.column_stack([np.ones(len(d)),v,l,l*l,v*l,v*v,l**3,v*l*l]+[s**k for k in range(1,7)]+[v*s,v*s*s,l*s,l*s*s])
M=[(d.ev>=a)&(d.ev<a+6) for a in(88,94,100,106)]+[(d.pull>=a)&(d.pull<b) for a,b in((-46,-25),(-25,-10),(-10,10),(10,25),(25,46))]
for n in dict.fromkeys(j[0] for j in J):
    o=np.empty((len(d),3)); [o.__setitem__(slice(i,None,2),np.fromfile(f'{S}/cg-{n}-{i}','<f4').reshape(-1,3)) for i in range(2)]; r=at28(d,o[:,0]); print('  %-6s'%n,W(r),'\n    less MLB:',' '.join('%+.1f (%+.2f)'%tuple(x) for x in r-m)); e=o[:,1]-X@np.linalg.lstsq(X,o[:,1],rcond=None)[0]; g=(o[:,2]-o[:,0]); print('    like balls apart, 88 94 100 106 | by side:',np.array([e[k.values].std() for k in M]).round(1),'| MLB\'s ball part',MS,'| the game\'s %.1f (4.8)'%g.std())
