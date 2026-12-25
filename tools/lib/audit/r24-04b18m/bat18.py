# The bat in our contact beside Savant's: attack angle and direction, balls in play. ours: attack = launch less what the off-centre hit and the noise gave; direction = the ball's less its own share of both.   SCR=.. python3 bat18.py ARM-SEED,.. S(sprayLA) C(cap)
import sys; sys.path.insert(0,__file__.rsplit('/',2)[0]+'/r24-04b15m'); from lib15 import *
m=mlb([2025,2026]).dropna(subset=['aa','bd']); q=np.concatenate([np.fromfile(f'{S}/pit/{a}.s15','<f4').reshape(-1,20) for a in sys.argv[1].split(',')]); s,c=map(float,sys.argv[3-1:4]); q=q[abs(q[:,19])<=45]
la=q[:,11]; pull=-q[:,19]; bd=pull+q[:,17]+s*np.clip(q[:,10],-c,c); ms={'MLB':(m.la.values,m.pull.values,m.bd.values,m.ev.values),'ours':(la,pull,bd,q[:,12])}
for n,(l,p,b,e) in ms.items():
    w=(e>=85)&(l>5)&(l<40); g=np.polyfit(p[w],b[w],2); print('%-5s direction of the bat: mean %.1f SD %.1f; at one direction of the ball SD %.1f; slope on the ball\'s direction %.2f; in the air pulled 25+ %.1f, other way 25+ %.1f'%(n,b.mean(),b.std(),(b[w]-np.polyval(g,p[w])).std(),np.polyfit(p[w],b[w],1)[0],b[w&(p>25)].mean(),b[w&(p<-25)].mean()))
print('MLB attack angle: mean %.1f SD %.1f; by launch 5-15 15-25 25-35 35-45: '%(m.aa.mean(),m.aa.std())+' '.join('%.1f/%.1f'%(x.mean(),x.std()) for a in(5,15,25,35) for x in[m.aa[(m.la>=a)&(m.la<a+10)]]))
h=q[:,7]; print('ours: lift from off-centre by the same launch: '+' '.join('%.1f/%.1f'%(x.mean(),x.std()) for a in(5,15,25,35) for x in[(la-q[:,10])[(la>=a)&(la<a+10)]])+' (launch less it: bat path, pitch, noise)')
