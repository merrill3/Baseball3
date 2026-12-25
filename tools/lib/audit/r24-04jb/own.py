# How far like balls land apart, under a law: the bat's rise (from an arm's own balls), the spin's draw (sd degrees) and the ball's own drag (ds): the two sized on MLB's by exit speed and by side (state.md 510b).   SCR=.. python3 own.py LAW.json 'NAME' ARM-SEED
from law import *
q=json.load(open(sys.argv[1]))[sys.argv[2]]; s=np.fromfile(f'{S}/pit/{sys.argv[3]}.s15','<f4').reshape(-1,20); la,ev,p,aa=s[:,11],s[:,12],-s[:,19],s[:,11]-s[:,10]
def left(la,ev,p,aa): k=(la>=20)&(la<40)&(ev>=88)&(ev<112)&(abs(p)<45); X=np.column_stack([np.ones(k.sum()),la[k],ev[k],p[k],p[k]**2,p[k]**3,la[k]*p[k],ev[k]*p[k],la[k]**2,ev[k]**2]); return (aa[k]-X@np.linalg.lstsq(X,aa[k],rcond=None)[0]).std()
d=data(); print('the bat\'s rise among like balls, spread in degrees: ours %.2f, MLB %.2f'%(left(la,ev,p,aa),left(d.la.values,d.ev.values,d.pull.values,d.aa.values)))
sa=left(la,ev,p,aa); t,P=spread(d,q,3,3,.05,sa); w=np.array([1,1,1,1,.8,.8,.8,.8,.8]); best=None
for sd in np.arange(0,5.1,.25):
    for ds in np.arange(0,.09,.0025):
        x=np.sqrt((P[0]**2+P[1]**2)*(sd/3)**2+P[2]**2*(ds/.05)**2+P[3]**2); c=(w*(x-MS)**2).sum()
        if best is None or c<best[0]: best=(c,sd,ds,x)
print('MLB, 88 94 100 106 | other line to pull line',MS); print('spin draw %.2f degrees, own drag %.4f:'%best[1:3],best[3].round(1),'| the rise alone',P[3].round(1))
