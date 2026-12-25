# Homers split in two: are there enough hard balls in the air (share), and do they leave the park as often as MLB's (rate)?   SCR=.. python3 homer18.py ARM,ARM FROM-TO
import sys; sys.path.insert(0,__file__.rsplit('/',2)[0]+'/r24-04b15m'); from lib15 import *
x,y=map(int,sys.argv[2].split('-')); m=mlb([2024,2025,2026]); D={'MLB':(m.ev.values,m.la.values,m.pull.values,(m.events=='home_run').values)}
for a in sys.argv[1].split(','): q=np.concatenate([np.fromfile(f'{S}/pit/{a}-{i}.bip','<f4').reshape(-1,17) for i in range(x,y+1)]); D[a]=(q[:,0],q[:,1],np.where(q[:,4]>0,q[:,2],-q[:,2]),np.isin(q[:,5].astype(int),[11]))
EV=[80,92,95,98,101,104,107,125]; LA=[15,20,25,30,35,45]; PL=[-46,-25,-10,10,25,46]
def cell(d): e,l,p,h=d; i=np.digitize(e,EV)-1; j=np.digitize(l,LA)-1; k=np.digitize(p,PL)-1; w=(i>=0)&(i<7)&(j>=0)&(j<5)&(k>=0)&(k<5); c=(i*25+j*5+k)[w]; return np.bincount(c,minlength=175)/len(e),np.bincount(c,h[w],175)/np.maximum(1,np.bincount(c,minlength=175)),h.mean(),h[~w].mean()*(~w).mean()
C={n:cell(d) for n,d in D.items()}; s0,r0=C['MLB'][:2]
print('homers in 1,000 balls in play; MLB %.1f'%(1000*C['MLB'][2]))
for n in list(D)[1:]:
    s,r,t,o=C[n]; print('%-6s %.1f: from how many balls of each kind %+.1f, from how often each kind leaves %+.1f'%(n,1000*t,1000*((s-s0)*(r+r0)/2).sum(),1000*((r-r0)*(s+s0)/2).sum()))
def by(t,f): print(t); [print('  %-8s'%n+' '.join('%14s'%('%.2f / %.1f'%(100*w.mean(),100*d[3][w].mean())) for w in f(*d[:3]))) for n,d in D.items()]
by('share of balls %, homers % of them: 95+ mph, launch 15-20 20-25 25-30 30-35 35-45',lambda e,l,p:[(e>=95)&(l>=a)&(l<b) for a,b in zip(LA,LA[1:])])
by('95+ mph, launch 20 to 40, other line -25 -10 +10 +25 pull line',lambda e,l,p:[(e>=95)&(l>=20)&(l<40)&(p>=a)&(p<b) for a,b in zip(PL,PL[1:])])
by('launch 20 to 40, 92-95 95-98 98-101 101-104 104-107 107+',lambda e,l,p:[(e>=a)&(e<b)&(l>=20)&(l<40) for a,b in zip(EV[1:],EV[2:])])
