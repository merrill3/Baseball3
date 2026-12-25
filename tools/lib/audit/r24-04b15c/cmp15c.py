# The lever in play beside the same rule by arithmetic, swing input by swing input.   SCR=.. PIT=.. python3 cmp15c.py FIT.json ARM SEED
import sys,json; from sim15c import *; from lib19 import ours,PIT
p={**P0,**json.load(open(sys.argv[1]))}; c=rows(); o=play(prep(c),p); d=ours(sys.argv[2],[int(sys.argv[3])]); q=np.fromfile(f'{PIT}/{sys.argv[2]}-{sys.argv[3]}.s16','<f4').reshape(-1,8); r=d.iloc[q[:,0].astype(int)]
s14=np.fromfile(f'{PIT}/{sys.argv[2]}-{sys.argv[3]}.s14','<f4').reshape(-1,5); s9=np.fromfile(f'{PIT}/{sys.argv[2]}-{sys.argv[3]}.s9','<f4').reshape(-1,18); i=q[:,0].astype(int)
A=dict(t=o['t'],x=o['x'],at=o['at'],la=o['la'],fair=o['off'],z=o['z'],ev=o['ev'],pw=o['fair'],off=c.raw1.values,mean=c['mean'].values,sd=c.sde.values,rad=c.rad.values)
B=dict(t=r.t.values,x=q[:,2],at=q[:,4],la=q[:,3],fair=1.-q[:,1],z=q[:,7],ev=r.ev.values,pw=r.inplay.values*1.,off=s9[i,14],mean=s9[i,2],sd=s14[i,4]*s9[i,8]*s9[i,9],rad=s9[i,11])
print('all contact, arithmetic / play. type: x mean, sd | attack mean, sd | launch less attack sd | kept by the rule | in play | mean, sd, reach of the swing | 50+ in play')
for t in range(8):
    f=lambda D:(lambda m:(D['x'][m].mean(),D['x'][m].std(),D['at'][m].mean(),D['at'][m].std(),(D['la']-D['at'])[m].std(),D['fair'][m].mean(),D['pw'][m].mean(),D['mean'][m].mean(),D['sd'][m].mean(),D['rad'][m].mean(),100*np.average(D['la'][m]>=50,weights=D['pw'][m])))(D['t']==t)
    print(T[t],' | '.join('%.2f/%.2f'%(a,b) for a,b in zip(f(A),f(B))))
