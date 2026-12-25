# (506b) Where each type's homers are won and lost: balls in play by launch, side and exit speed.   SCR=.. python3 -I sink15.py TYPE NAME=glob ..   (engine-cache seasons)
import pandas as pd,numpy as np,glob,sys,os; S=os.environ['SCR']; t=sys.argv[1]
def L(p): return pd.concat([pd.read_csv(f,sep='\t',usecols=['pitch_type','stand','events','launch_speed','launch_angle','spray','inplay','bunt','game_date'],low_memory=False) for f in sorted(glob.glob(p))])
M=pd.concat([pd.read_pickle(f'{S}/m/mlb-{y}.pkl') for y in(2024,2025,2026)]); M=M[(M.inplay==1)&(M.t==t)]; D={'MLB':(M.ev.values.astype(float),M.la.values.astype(float),M.pull.values.astype(float),(M.events=='home_run').values)}
for a in sys.argv[2:]:
    n,p=a.split('='); d=pd.concat([L(q+'/pitches-*') for q in p.split(',')]); d=d[(d.inplay==1)&(d.bunt!=1)&(d.pitch_type==t)]; s=d.spray.astype(float).values; D[n]=(d.launch_speed.astype(float).values,d.launch_angle.astype(float).values,np.where(d.stand=='R',-s,s),(d.events=='home_run').values)
print(t,' balls in play | homers per 100, all:',' '.join(f'{n} {100*h.mean():.2f} ({len(h)})' for n,(e,l,p,h) in D.items()))
print('%-34s'%'per 100 balls in play of the type',' | '.join('%-23s'%(n+': balls, homers, rate') for n in D))
R=lambda f:' | '.join('%6.2f %6.2f %6.1f   '%(100*z.mean(),100*(z&h).mean(),100*h[z].mean() if z.sum()>20 else np.nan) for e,l,p,h in D.values() for z in[f(e,l,p)])
A=lambda e,l,p:(l>=20)&(l<40)
for n,f in (('launch 15-20, 95+',lambda e,l,p:(l>=15)&(l<20)&(e>=95)),('in the air 20-40, all',A),('  95 to 100 mph',lambda e,l,p:A(e,l,p)&(e>=95)&(e<100)),('  100 to 105',lambda e,l,p:A(e,l,p)&(e>=100)&(e<105)),('  105+',lambda e,l,p:A(e,l,p)&(e>=105)),('  95+ pulled 15+',lambda e,l,p:A(e,l,p)&(e>=95)&(p>15)),('  95+ middle',lambda e,l,p:A(e,l,p)&(e>=95)&(abs(p)<=15)),('  95+ pushed 15+',lambda e,l,p:A(e,l,p)&(e>=95)&(p<-15)),('launch 40+',lambda e,l,p:l>=40)): print('%-34s'%n,R(f))
