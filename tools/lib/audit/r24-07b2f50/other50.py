# 7b2f50 (722): read only, nothing here counts in the verdict. Full tables to out/other50TAG.txt; the screen gets what is past two errors.
# SEEDS=.. python3 -W ignore other50.py J0 J0n J1 J1n [TAG]
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib50 import *; sys.path.insert(0,H5+'/../r24-07b2f47'); from lib47 import cntM,cntO
a0,a0n,a1,a1n=sys.argv[1:5]; tag=sys.argv[5] if len(sys.argv)>5 else ''; F=open(H5+'/out/other50%s.txt'%tag,'w'); proof([a0,a1]); m=M48(); O={a:O48(a).copy() for a in (a0,a1)}
def sv(d,x,q,k=100):   # share x of q, its error with the years' spread, n
    w=np.ones(len(d)) if 'wb' not in d else d.wb.values; x,q=np.asarray(x,bool),np.asarray(q,bool); N=(w*q).sum()
    if N==0: return np.nan,np.nan,0
    p=(w*x*q).sum()/N; v=[(w*x*q*(d.y.values==y)).sum()/max((w*q*(d.y.values==y)).sum(),1e-9) for y in sorted(d.y.unique())]; return k*p,k*se(p,N*N/(w*w*q).sum(),v),int(q.sum())
def line(s,f,k=100,show=True):   # f: frame -> (counted, out of)
    r=[sv(d,*f(d),k) for d in (m,O[a0],O[a1])]; z=[(r[i][0]-r[0][0])/np.hypot(r[i][1],r[0][1]) for i in (1,2)]; t='%-44s MLB %.1f (%.1f) n %d | today %.1f %+.1f | arm %.1f (%.1f) %+.1f%s n %d'%(s,*r[0],r[1][0],z[0],r[2][0],r[2][1],z[1],'*' if abs(z[1])>2 else '',r[2][2]); print(t,file=F)
    if show and abs(z[1])>2: print(t)
def head(s): print('\n== '+s,file=F); print('== '+s)
r5=np.random.default_rng(11); m['ft']=np.hypot(m.px,m.pz); u=lambda n:r5.uniform(-7.5,7.5,n)
for o in O.values(): n=len(o); o['ft']=np.hypot(np.round(o.x/15)*15+u(n),np.round((o.z-.5)/15)*15+.5+u(n))
i4=lambda d:(d.end.between(3,6)&d.ft.notna()).values
def qt(x,w,q): i=np.argsort(x); c=np.cumsum(w[i]); return [x[i][np.searchsorted(c,c[-1]*t)] for t in q]
Q=(.1,.25,.5,.75,.9); head('pick-up feet of the four (MLB tracked, the untracked borrow a like play\'s), 10 25 50 75 90; then hits of 100 they had, by MLB\'s own feet bands'); 
for e,(a,b) in enumerate(EV):
    for l,(c,t) in enumerate(LA):
        C=lambda d:(i4(d)&(d.ev>=a)&(d.ev<b)&(d.la>=c)&(d.la<t)).values if hasattr(i4(d)&(d.ev>=a),'values') else np.asarray(i4(d)&(d.ev>=a)&(d.ev<b)&(d.la>=c)&(d.la<t))
        P=[qt(d.ft.values[C(d)],d.wb.values[C(d)],Q) for d in (m,O[a0],O[a1])]; s='%s %s'%(en[e],ln_[l]); tx='%-20s feet: MLB %s | today %s | arm %s'%(s,*[' '.join('%.0f'%x for x in p) for p in P]); print(tx,file=F); print(tx)
        B=[0]+list(P[0])+[999]; BN=['under 10th','10-25','25-50','50-75','75-90','over 90th']
        for j in range(6): line('  hits of had, %s, %s'%(s,BN[j]),lambda d,j=j:(d.hit,C(d)&(d.ft>=B[j]).values&(d.ft<B[j+1]).values))
head('double plays and gone by the ball\'s feet from second (719\'s bands; written places), first only, under two outs')
for d in [m]+list(O.values()): d['d2']=np.hypot(d.x,d.z-B2[1])
for p,n in ((4,'second'),(6,'short')):
    for a,b in ((0,8),(8,15),(15,22),(22,30),(30,45)):
        q=lambda d:(d.fd&(d.end==p)&(d.d2>=a)&(d.d2<b)).values
        line('double plays, %s, %d to %d ft'%(n,a,b),lambda d:(d.turn,q(d))); line('gone, %s, %d to %d ft'%(n,a,b),lambda d:(d.gone,q(d)))
        line('double plays of gone, %s, %d to %d ft'%(n,a,b),lambda d:(d.turn,q(d)&np.asarray(d.gone,bool)))
        line('  under 75 mph, double plays, %s, %d to %d ft'%(n,a,b),lambda d:(d.turn,q(d)&(d.ev<75).values))
head('each man\'s errors of 100 balls he had, by kind (own glove, throw, rest; c: with the words\' charges on hits and other)')
for p,n in MP:
    for c,t in (('a','all on reached-by-error'),('glove','own glove'),('throw','throw'),('rest','kinds ours never has'),('c','with errors on hits and other')):
        r=[]
        for d in (m,O[a0],O[a1]): x=(cntM(d,p,c) if d is m else cntO(d,p,c)); q=((d.end if d is m else d.qm)==p).values; r.append([100*x.sum()/q.sum()]+[100*x[d.y.values==y].sum()/q[d.y.values==y].sum() for y in sorted(d.y.unique())]+[100*np.sqrt(max(x.sum(),1))/q.sum()])
        e=[max(v[-1],np.std(v[1:-1],ddof=1)/np.sqrt(len(v)-2)) for v in r]; z=(r[2][0]-r[0][0])/np.hypot(e[2],e[0]); t='%-8s %-32s MLB %.2f (%.2f) | today %.2f | arm %.2f (%.2f) %+.1f%s'%(n,t,r[0][0],e[0],r[1][0],r[2][0],e[2],z,'*' if abs(z)>2 else ''); print(t,file=F); print(t) if abs(z)>2 else 0
head('known misses: who has the chop under -35 by speed; the slow level ball; (feet above)')
for a,b in ((0,60),(60,85),(85,200)):
    for p,n in MP+((2,'catcher'),): line('chop under -35, %d to %d mph: %s'%(a,b,n),lambda d:((d.end==p).values,((d.la< -35)&(d.ev>=a)&(d.ev<b)).values))
for p,n in MP: line('level (-10 up) under 60 mph: '+n,lambda d:((d.end==p).values,((d.la>=-10)&(d.ev<60)).values))
head('double plays with caught balls in the out-of (715a), by state')
for t,b in (('first',1),('first and second',3),('first and third',5),('full',7)):
    for p,n in MP: line('%s, %s, catches in'%(t,n),lambda d:(d.turn,((d.bases==b)&(d.outs<2)&(d.end==p)).values)); line('%s, %s, catches out'%(t,n),lambda d:(d.turn,((d.bases==b)&(d.outs<2)&(d.end==p)).values&~d.air.values.astype(bool)))
head('guards: infield hits on the fair ruler (of 1,000 low balls, MLB\'s bat)'); line('infield hits',lambda d:(d.hit&d.end.between(1,6),np.ones(len(d),bool)),1000); line('hits, all low balls',lambda d:(d.hit,np.ones(len(d),bool)),1000)
g=F
for a in (a0,a0n,a1,a1n):
    b=[[float(v) for v in open(W+'s31/%s-%d.f32.b'%(a,s)).read().split()] for s in SE]; r=[v[2]/v[0]/2 for v in b]; L=[]
    for s in SE: d=pd.concat([pd.read_csv(f,sep='\t',usecols=['game_pk','events']) for f in glob.glob(W+'s31/%s-%d/pitches-*.tsv.gz'%(a,s))]); n=d.game_pk.nunique(); L.append([d.events.isin(['grounded_into_double_play','double_play']).sum()/n,(d.events=='field_error').sum()/n])
    t='%s runs a team-game %.3f (%s); a game: double plays %.3f, reached on error %.3f'%(a,np.mean(r),' '.join('%.2f'%v for v in r),*np.mean(L,0)); print(t); print(t,file=F)
d=pd.concat([pd.read_csv(f,encoding='utf-8-sig',usecols='game_pk at_bat_number events'.split()) for f in glob.glob(W+'bip/bip-*.csv')]).drop_duplicates(['game_pk','at_bat_number']); n=d.game_pk.nunique(); t='MLB a game: double plays %.3f, reached on error %.3f'%(d.events.isin(['grounded_into_double_play','double_play']).sum()/n,(d.events=='field_error').sum()/n); print(t); print(t,file=F)
