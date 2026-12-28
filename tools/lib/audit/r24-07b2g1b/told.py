# 7b2g1b part 2.8 and 3.12: a paper point read whole, on swings the fit never saw: misses, fouls, strikeouts and walks (by MLB's own counts), place, the bat's direction and climb, by kind, speed and gap.   python3 -W ignore told.py POINT[,POINT..] [2026]   (POINT: base, or out/door-POINT.json)
from door import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); d=swings(160000,Y,seed=11); write(d); i=(d.bat_speed>=50).values; g=pd.read_pickle('/root/w/chain.pkl').loc[list(Y)].groupby(['balls','strikes']).sum(); CH=(g.T/g.sum(axis=1)).T
def chain(D):   # strikeouts and walks of 100 at bats: MLB's takes and swings by count, the swing's end from D
    w=D.groupby([D.balls.clip(0,3),D.strikes.clip(0,2),'c']).size().unstack().fillna(0); w=(w.T/w.sum(axis=1)).T; P={(0,0):1.}; K=B=0
    for n in range(40):
        N={}
        for (b,s),p in P.items():
            c=CH.loc[(b,s)]; q=w.loc[(b,s)]; miss,foul=c.swing*q[0],c.swing*q[1]; st=c.called+miss
            if b==3: B+=p*c.ball
            else: N[(b+1,s)]=N.get((b+1,s),0)+p*c.ball
            if s==2: K+=p*st; N[(b,2)]=N.get((b,2),0)+p*foul
            else: N[(b,s+1)]=N.get((b,s+1),0)+p*(st+foul)
        P=N
    return 100*K,100*B
kind=lambda D,f:T([f(D[D.k==k]) for k in range(6)]); Q3=[.1,.5,.9]
print('## swings',Y,len(d)); km=chain(d); print('MLB by the chain: strikeouts %.1f, walks %.1f'%km)
for nm in sys.argv[1].split(','):
    if nm =='base': su={}
    else: p=json.load(open('out/door-%s.json'%nm)); su=setup(p)
    e=told(d,run(su,'told')); print(); s=score(d,e,nm); kk=chain(e); print('  strikeouts %.1f (less MLB %+.1f), walks %.1f (%+.1f)'%(kk[0],kk[0]-km[0],kk[1],kk[1]-km[1]))
    ty=np.array(d.pitch_type.map(TM)); print('  misses less MLB by type, FF SI FC SL ST CU CH FS: %s'%T([100*((e.c.values[ty==j]==0).mean()-(d.c.values[ty==j]==0).mean()) for j in range(8)],'%+5.1f'))
    t=lambda D,c=None:D[i&((D.c>0) if c is None else (D.c==c))]
    print('  misses less MLB, 0 1 2 strikes: %s'%T([100*((e[e.strikes==s].c==0).mean()-(d[d.strikes==s].c==0).mean()) for s in range(3)],'%+5.1f'),'| with two strikes by kind',T([100*((e[(e.strikes==2)&(e.k==k)].c==0).mean()-(d[(d.strikes==2)&(d.k==k)].c==0).mean()) for k in range(6)],'%+5.1f'))
    a,b=t(e),t(d); print('  place, touched, less MLB, by kind   10 %s | 50 %s | 90 %s'%tuple(T([a[a.k==k].front.quantile(q)-b[b.k==k].front.quantile(q) for k in range(6)],'%+5.1f') for q in Q3))
    for sd,R in (('right',True),('left',False)):
        x,y=a[a.R==R],b[(b.R==R)&b.ad.notna()]; print('  direction, touched, %-5s less MLB   10 %s | 50 %s | 90 %s'%((sd,)+tuple(T([x[x.k==k].ad.quantile(q)-y[y.k==k].ad.quantile(q) for k in range(6)],'%+5.1f') for q in Q3)))
    x,y=t(e,2),t(d,2); y=y[y.aa.notna()]; print('  climb, fair, less MLB               10 %s | 50 %s | 90 %s'%tuple(T([x[x.k==k].aa.quantile(q)-y[y.k==k].aa.quantile(q) for k in range(6)],'%+5.1f') for q in Q3)); 
    f=lambda D,c:np.array([D[D.g==j][c].median() for j in range(9)]); print('  by gap: direction, touched less MLB %s | climb, fair less MLB %s'%(T(f(a,'ad')-f(b,'ad'),'%+5.1f'),T(f(x,'aa')-f(y,'aa'),'%+5.1f')))
    sb=[60,76,79,82,85,88,91]; h=lambda D,c:np.array([D[D.k.isin([3,4,5])&D.v.between(u,w)][c].median() for u,w in zip(sb,sb[1:])]); print('  slow pitches by speed 60 76 79 82 85 88-91: direction less MLB %s | climb %s | place %s'%(T(h(a,'ad')-h(b,'ad'),'%+5.1f'),T(h(x,'aa')-h(y,'aa'),'%+5.1f'),T(h(a,'front')-h(b,'front'),'%+5.1f')))
    zb=[0,1.6,2,2.4,2.8,3.2,5]; h=lambda D,c:np.array([D[D.k.isin([3,4,5])&D.z.between(u,w)][c].median() for u,w in zip(zb,zb[1:])]); print('  slow pitches low to high: direction less MLB %s | climb %s | place %s'%(T(h(a,'ad')-h(b,'ad'),'%+5.1f'),T(h(x,'aa')-h(y,'aa'),'%+5.1f'),T(h(a,'front')-h(b,'front'),'%+5.1f')))
    m=lambda D,j,k:100*(D[(D.g==j)&(D.k==k)].c==0).mean() if ((D.g==j)&(D.k==k)).sum()>=400 else np.nan
    print('  misses less MLB, kind by gap step: '+' | '.join('%s %s'%(KD[k][:6],T([m(e,j,k)-m(d,j,k) for j in range(9)],'%+5.1f')) for k in range(6)))
    sd=lambda D,by,c:D.groupby(by)[c].std(); hb=e[(e.launch_speed>=95) if 'launch_speed' in e else (e.ev>=95)]; hb=hb[hb.la.between(0,40)&(hb.c>0)]; print('  hard balls (95 up, 0 to 40): fouls %.1f of 100, past a line %.1f (MLB 13.3, all past)'%(100*(hb.c==1).mean(),100*(hb.r==2).mean()),'| exit speed, fair: 10 25 50 75 90 %s (MLB %s) | launch, fair %s (MLB %s)'%(T(q5(e[e.c==2].ev)),T(q5(d[(d.c==2)&d.launch_speed.notna()].launch_speed)),T(q5(e[e.c==2].la)),T(q5(d[(d.c==2)&d.launch_angle.notna()].launch_angle))))
    E1,E2=e[e.c==2],d[(d.c==2)&d.launch_speed.notna()&d.launch_angle.notna()]; print('  in the wrong place, of 100 fair: exit speed %.1f (near %.1f, slow %.1f, slower %.1f), launch %.1f | exit speed 25th by gap %s (MLB %s)'%(wrong(E1.ev,E2.launch_speed,EB),*[wrong(E1[E1.g.isin(g_)].ev,E2[E2.g.isin(g_)].launch_speed,EB) for g_ in ([0,1,2],[3,4,5],[6,7,8])],wrong(E1.la,E2.launch_angle,LB),T([E1[E1.g==j].ev.quantile(.25) for j in range(9)]),T([E2[E2.g==j].launch_speed.quantile(.25) for j in range(9)])))
    vb=[88,91,93,95,97,103]; mv=lambda D:np.array([100*(D[(D.k==0)&D.v.between(u,w)].c==0).mean() for u,w in zip(vb,vb[1:])]); fv=lambda D:np.array([100*(D[(D.k>=3)&(D.v+D.gap).between(u,w)].c==0).mean() for u,w in zip(vb,vb[1:])]); print('  four-seamers\' misses by speed 88 91 93 95 97 up less MLB %s | slow pitches\' misses by his fastballs\' speed %s'%(T(mv(e)-mv(d),'%+5.1f'),T(fv(e)-fv(d),'%+5.1f')))
    z=np.random.default_rng(1).integers(0,2,len(e)); o=[]
    for q in ([0,1],[3,4,5]): h=e[e.k.isin(q)].assign(m=(e.c==0)*100.,z=z[e.k.isin(q).values]).groupby(['hid','z']).m.agg(['mean','size']).unstack(); h=h[(h['size']>=60).all(axis=1)]; o.append(np.sqrt(max(0,np.cov(h['mean'][0],h['mean'][1])[0,1])))
    h=e[e.c>0].assign(z=z[(e.c>0).values]).groupby(['hid','z']).front.agg(['mean','size']).unstack(); h=h[(h['size']>=60).all(axis=1)]; print('  our hitters, true spread: misses on fastballs %.1f, on slow pitches %.1f points; place %.2f in'%(*o,np.sqrt(max(0,np.cov(h['mean'][0],h['mean'][1])[0,1]))))
    x,y=e[i&(e.c==2)].dropna(subset=['aa','ad']),d[i&(d.c==2)&d.aa.notna()&d.ad.notna()&d.launch_angle.notna()&d.p.notna()]; LB2=[(8,12),(12,16),(16,20),(20,24),(24,28),(28,32),(32,38)]
    sp=lambda D,c:[np.subtract(*D[D[c].between(u,w)].aa.quantile([.9,.1])) for u,w in LB2]; md=lambda D,c:[D[D[c].between(u,w)].aa.median() for u,w in LB2]
    print('  climb by launch 10 14 18 22 26 30 35: span %s (MLB %s) | middle less MLB %s'%(T(sp(x,'la')),T(sp(y,'launch_angle')),T(np.array(md(x,'la'))-md(y,'launch_angle'),'%+5.1f')))
    for sd,R in (('right',True),('left',False)): p1,p2=x[x.R==R],y[y.R==R]; b1,b2=np.polyfit(p1.ad,p1.aa,1),np.polyfit(p2.ad,p2.aa,1); print('  tie of climb to direction, %-5s slope %.2f (MLB %.2f), scatter %.1f (%.1f)'%(sd,b1[0],b2[0],(p1.aa-np.polyval(b1,p1.ad)).std(),(p2.aa-np.polyval(b2,p2.ad)).std()),end='')
    print()
    x,y=e[(e.c==2)&(e.land.abs()<=45)],d[(d.c==2)&d.p.notna()&d.launch_angle.notna()&(d.p.abs()<=45)]; D6=np.arange(-45,46,15); print('  landing by direction, of 100 in the wrong place (15 degree steps): low balls (under 10) right %.1f, left %.1f; above 10 %.1f | hard flies (95 up, over 25) past 30 the other way %.1f (MLB %.1f) | climb from the opposite line to the pull line %.1f (MLB %.1f)'%(
      *[wrong(x[(x.la<10)&(x.R==R)].land,y[(y.launch_angle<10)&(y.R==R)].p,D6) for R in (True,False)],wrong(x[x.la>=10].land,y[y.launch_angle>=10].p,D6),100*(x[(x.ev>=95)&(x.la>25)].land<-30).mean(),100*(y[(y.launch_speed>=95)&(y.launch_angle>25)].p<-30).mean(),
      *[D[D[c]>30].aa.median()-D[D[c]<-30].aa.median() for D,c in ((x,'land'),(y,'p'))]))
