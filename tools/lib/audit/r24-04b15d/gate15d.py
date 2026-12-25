# The brief's direction gates for played arms: fair balls' 10 25 50 75 90th by launch (eight bands, off MLB on average), hard flies' sides, grounders and balls under 60 mph by exit speed.   SCR=.. python3 gate15d.py ARM:901-904 ..
#   MLB: 2024 to 2026, fair balls with bat tracking (mdir()). Ours: where the ball is fielded or lands, inside 45 degrees.
from sim15d import *; from dir15d import con
D=mdir(); d=con(); d=d[d.fair]; j='/'.join; EV=((0,60),(60,75),(75,85),(85,95),(95,130)); W=np.array(D['n'])
soft=lambda e,l,p:' | '.join('%s %s'%(n,j('%.0f'%v for v in np.percentile(p[m],Q))+' (%.1f%%)'%(100*m.mean())) for n,m in(('under 60, launch under 10',(e<60)&(l<10)),('10 to 40',(e<60)&(l>=10)&(l<40)),('40+',(e<60)&(l>=40))))
print('MLB  by launch',' | '.join(j('%.0f'%v for v in x) for x in D['Q'])); print('  ',soft(d.launch_speed.values,d.launch_angle.values,d.pull.values))
for a in sys.argv[1:]:
    n,r=a.split(':'); u,v=map(int,r.split('-')); b=np.concatenate([np.fromfile(f'{S}/pit/{n}-{s}.bip','<f4').reshape(-1,17) for s in range(u,v+1)]); b=b[abs(b[:,3])<45]; e,l,p=b[:,0],b[:,1],b[:,3]
    q=np.array([np.percentile(p[(l>=x)&(l<y)],Q) for x,y in zip(LBD,LBD[1:])]); h=(e>=95)&(l>=20)&(l<40); print(n,r,'| gap %.2f (gate 2.5), weighed by balls %.2f | 95+ at 20 to 40 pulled 15+ %.1f (35 to 39), other %.1f (%.1f)'%(abs(q-D['Q']).mean(),np.average(abs(q-D['Q']).mean(1),weights=W),100*(p[h]>=15).mean(),100*(p[h]<=-15).mean(),D['o15'])); print('  by launch',' | '.join(j('%.0f'%v for v in x) for x in q)); print('   gap of each band',abs(q-D['Q']).mean(1).round(1)); g=l<10; print('  grounders by exit speed, middle: ours',[round(float(np.median(p[g&(e>=x)&(e<y)])),1) for x,y in EV],'MLB',D['gb'][:,2].round(1)); print('  ',soft(e,l,p))
