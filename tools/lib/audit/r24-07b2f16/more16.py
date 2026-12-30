# 7b2f16 (679), part 3's extra reads: errors by the runner's seconds on all low balls an infielder touched, where read 1's gap lies by man, and one arm less another.   python3 -I -W ignore more16.py ARM ..
import sys; exec(open('read16.py').read().split("if __name__")[0])
M=mlball(); E0=mlb(); E0=E0[E0.man.between(1,6)&E0.h2f.notna()]; O={a:ours(a) for a in ARMS}; T={a:touch(o) for a,o in O.items()}
print('errors of 100 low balls first touched by an infielder, by seconds to first %s | all | a second'%' '.join(BN))
def row(a,d): d=d.copy(); d['b']=np.digitize(d.h2f,EDGE)-1; c=curve(d,'err'); z=line(d,'err'); print('    %-5s %s | %5.2f | %+.2f (%.2f)'%(a,' '.join('%5.2f'%v for v in c[0]),z[2],*z[:2]))
def chop(d,a): return d.la<(-15 if a=='MLB' else -15.5)
SETS=(('all',lambda d,a:np.ones(len(d),bool)),('hard, not a chop',lambda d,a:(d.ev>=85)&~chop(d,a)),('soft, not a chop',lambda d,a:(d.ev<85)&~chop(d,a)),('chops',chop))
for nm,s in SETS:
    print('  '+nm)
    for a,d in [('MLB',E0)]+list(T.items()): row(a,d[s(d,a)])
print('\nread 1 by who touched it first: infield hits of 100 balls in play, and what each man adds to a ft/s (low balls); the rest is balls of 10 degrees and up')
m=M[M.v.notna()&M.said].copy(); D={'MLB':m}
for a in ARMS: D[a]=oursall(a)
for a,d in D.items():
    low=d.la<(10 if a=='MLB' else 9.5); mean=d.v.mean(); vv=((d.v-mean)**2).sum()
    if a=='MLB': man=d.man.where(d.man<7,0); w=np.ones(len(d)); h=(d.hit&d.man.between(1,6)).values
    else:
        g=((d.past>=0)&~d.inn&d.hit&low).values; k=min(1,KNOCKED/(1000*g.sum()/low.sum())); man=pd.Series(np.where(g,d.past+1,np.where(d.inn,d.who+1,0)),index=d.index); h=(d.hit&d.inn).values+k*g
    y=100*h.astype(float); out=[]
    for n,q in [(n,(man==p)&low) for n,p in (('P',1),('C',2),('1B',3),('2B',4),('3B',5),('SS',6))]+[('10+ deg',~low)]: z=y*q.values; out.append('%s %.2f %+.3f'%(n,z.mean(),((d.v-mean)*(z-z.mean())).sum()/vv))
    print('  %-5s all %.2f %+.3f | %s'%(a,y.mean(),((d.v-mean)*(y-y.mean())).sum()/vv,' | '.join(out)))
