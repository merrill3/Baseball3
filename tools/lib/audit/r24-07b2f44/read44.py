# 7b2f44 (713): part 3. 1 = doubled off by launch, base, man, exit speed, seconds; 2 = double plays both ways, by man; 3 = guards beside the null pair.  Counts only.   python3 -I -W ignore read44.py 1|2|3
import sys; PT=sys.argv[1]; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib44 import *
AR=['t14','t14n','t15']; proof(AR); f0=lambda v:' '.join('%.0f'%x for x in v)
def row(n,m,O,c='db'):
    x=sh(m,c); D=[sh(o,c) for o in O]; y=D[-1]; e=np.hypot(x[1],y[1]) or 1; few=min(len(m),len(O[-1]))<30
    print('%-24s MLB %.1f (%s) %.1f n %d | t14 %.1f t14n %.1f | t15 %.1f (%s) %.1f n %d | %+.1f, %.1f errors%s'%(n,x[0],f0(x[2]),x[1],len(m),D[0][0],D[1][0],y[0],f0(y[2]),y[1],len(O[-1]),y[0]-x[0],abs(y[0]-x[0])/e,' few' if few else '*' if abs(y[0]-x[0])>2*e else ''))
if PT=='1':
    m=mlb44(); O=[ours44(a) for a in AR]; I=lambda d:d[d.who.isin(INF)]; cut=lambda d,a,b,c='la':d[(d[c]>=a)&(d[c]<b)]; u=lambda d:cut(I(d),-99,25); w=lambda f:(f(m),[f(o) for o in O])
    print('THE PINNED BANDS'); [row(n,*w(lambda d:cut(u(d),a,b,'tc'))) for n,a,b in BANDS]; A=lambda d:d[(d.who.isin(INF)&(d.la>=25))|d.who.isin((7,8,9))]
    s=lambda z:'%.2f (%s) %.2f'%(z[0],' '.join('%.1f'%v for v in z[2]),z[1]); print('the look: MLB',s(sh(A(m))),'| t14',s(sh(A(O[0]))),'| t15',s(sh(A(O[2]))))
    print('UNFITTED, by launch'); [row(n,*w(lambda d:cut(I(d),a,b))) for n,a,b in LA]; row('outfielders',*w(lambda d:d[d.who.isin((7,8,9))])); row('all under 25',*w(u))
    k=3*2349/2268; print('a season of 2,268 games: '+'; '.join('%s MLB %.0f, t14 %.0f, t15 %.0f'%(n,f(m).db.sum()/k,f(O[0]).db.sum()/4,f(O[2]).db.sum()/4) for n,f in [(n,lambda d,a=a,b=b:cut(I(d),a,b)) for n,a,b in LA]+[('outfielders',lambda d:d[d.who.isin((7,8,9))])]))
    for n,a,b in LA: [row('%s, man on %d'%(n,i),*w(lambda d:cut(I(d),a,b)[lambda z:z['on%d'%i]]),'db%d'%i) for i in (1,2,3)]
    for n,a,b in LA: [row('%s, %s'%(n,nm[p]),*w(lambda d:cut(I(d),a,b)[lambda z:z.who==p])) for p in (3,4,6,5,1)]
    for n,a,b in LA[:2]: q=cut(I(m),a,b).ev.median(); [row('%s, %s %.0f mph'%(n,t,q),*w(lambda d:cut(cut(I(d),a,b),x,y,'ev'))) for t,x,y in (('under',0,q),('from',q,999))]
if PT=='2':
    m=F1(mlb36()); m6=mlb26(); O=[]
    for a in AR: o=ours37(m6,a); x=np.concatenate([np.fromfile(W+'s31/%s-%d.f32.p41'%(a,s),'f4').reshape(-1,2) for s in SE]); assert len(x)==len(o); o['d41']=x[:,1]>0; o=F1(o); o['two']=o.turn|o.d41; O.append(o)
    m['two']=m.turn
    for p in (3,4,6,5,1): g=lambda d:d[d.end==p]; row(nm[p]+', catches out',g(m)[lambda d:~d.air],[g(o)[lambda d:~d.air] for o in O],'two'); row(nm[p]+', catches in',g(m),[g(o) for o in O],'two')
if PT=='3':
    K={a:[json.load(open(W+'s31/%s-%d.f32.g'%(a,s))) for s in SE] for a in AR}; q=lambda v:(np.mean(v),np.std(v,ddof=1)/2)
    def g(n,f,d=0):
        R={a:q([f(k) for k in K[a]]) for a in AR}; x,z,y=R['t14'],R['t14n'],R['t15']; e=np.hypot(x[1],y[1]); print(('%-26s t14 %.{0}f (%.{0}f) | t14n %.{0}f | t15 %.{0}f (%.{0}f) | %+.{0}f, null %+.{0}f%s'.format(d))%(n,*x,z[0],*y,y[0]-x[0],z[0]-x[0],' MOVED' if abs(y[0]-x[0])>max(2*e,abs(z[0]-x[0])) else ''))
    for i,b in enumerate(('first','second','third')): g('tag-up tries from '+b,lambda k:k['tag'][i]); g('   outs',lambda k:k['tag'][i]-k['tagOk'][i]); g('   safe of 100',lambda k:100*k['tagOk'][i]/max(1,k['tag'][i]),1)
    print('(from third, safe = sacrifice flies)')
    for i in (0,1): g('steals of %s'%('second','third')[i],lambda k:k['steal'][i]); g('   safe of 100',lambda k:100*k['stealOk'][i]/max(1,k['steal'][i]),1)
    import collections
    for n,a,b in (('10 to 25',10,25),('25 to 50',25,50),('50 up',50,99)):
        R={}
        for t in AR:
            v=[]
            for s in SE: d=pd.concat([pd.read_csv(f,sep='\t',usecols='inplay foul events launch_angle'.split()) for f in glob.glob(W+'s31/%s-%d/pitches-*.tsv.gz'%(t,s))]); d=d[(d.inplay==1)&(d.launch_angle>=a)&(d.launch_angle<b)]; v.append(100*(~d.events.isin(['single','double','triple','home_run','field_error'])).mean())
            R[t]=q(v)
        print('outs of 100, %s: '%n+' | '.join('%s %.2f (%.2f)'%(t,*R[t]) for t in AR))
    for t in AR: b=[[float(v) for v in open(W+'s31/%s-%d.f32.b'%(t,s)).read().split()] for s in SE]; print('runs a team-game, read only:',t,'%.3f (%s)'%(sum(v[2] for v in b)/2/sum(v[0] for v in b),' '.join('%.2f'%(v[2]/v[0]/2) for v in b)))
