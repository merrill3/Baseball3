# 7b2q9: what beside642.py and gates642.py don't print: short by the clock, each arm against its own chances, the runners' going rates, who has it by side with errors and the pairs that cancel, and one arm less another row by row. Written before any seed of 651 to 658 was read.   python3 -I -W ignore read646.py ARM,ARM SEED .. > out/read.txt     (the first arm less the second at the end; seasons in /root/w/r642)
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../r24-07b2q8',H+'/../r24-07b2q7']; from lib643 import *; import habit642 as hb
A=sys.argv[1].split(','); S=tuple(int(x) for x in sys.argv[2:]); Q={a:load(a,S) for a in A}; N={a:arm(a,H if a.startswith('second3') else H7) for a in A if a!='hbfw'}; mp=plays(); f1=lambda v:' '.join('%5.1f'%x for x in v)
def z(q,n): x=base(q,n); return np.where(q.short,x+n['clock']*q.F.values+hat(q.sdir.values,n['KI'])@np.array(n['turn']),x) if 'clock' in n else x
P={a:pgo(Q[a],N[a],z(Q[a],N[a])) for a in N}
two=lambda q:q[(q.occ==2)&(q.code!=4)].copy()
print('seeds',S,'| plays with the man on second not forced, under two out:',{a:len(Q[a]) for a in A})
print('\n1. SHORT BY THE CLOCK, second alone: log-odds a second the ball beats him by (error); slices of direction, his speed and a habit in the fit (clock642.py\'s simple()). MLB -1.15 (.16)')
for a in A:
    k=two(Q[a]); k=k[k.short]; k['sl']=np.clip(np.digitize(k.sp,E)-1,0,9); g=k.groupby('sl').go; k=k[g.transform('mean').between(.02,.98)&(g.transform('size')>=20)].reset_index(drop=True); X=np.c_[(k.sl.values[:,None]==np.unique(k.sl))*1.,k.v-27.5,k.F-k.F.mean()]; t,e,_=hb.fit(X,k.go.values,np.unique(k.who2,return_inverse=True)[1]); d=t[-2]+1.15
    print('  %-9s %+.2f (%.2f), plays %d, sd of the seconds %.2f | from MLB\'s: %+.1f of the pair\'s errors, %+.1f of MLB\'s alone | %s'%(a,t[-2],e[-2],len(k),k.F.std(),d/np.hypot(e[-2],.16),d/.16,'pass' if abs(d)<=2*np.hypot(e[-2],.16) else 'MISS'))
print('   goes of 100 at short by the seconds (plays): '); c=[-9,-.5,-.25,0,.25,.5,1,9]
for a in A: k=two(Q[a]); k=k[k.short]; print('  %-9s %s'%(a,' | '.join('%s %.0f (%d)'%(i,100*g.go.mean(),len(g)) for i,g in k.groupby(pd.cut(k.F,c),observed=False))))
print('\n2. EACH ARM AGAINST ITS OWN CHANCES, the way open: plays, went of 100, expected (its draws\' error), errors apart | thrown at him, expected, errors')
for a in N:
    q=Q[a]; p=P[a]; o=((q.open==1)&(q.occ==2)&(q.code!=4)).values; go=(q.go==1).values; t=pth(q,N[a]); b=go&(q.choice!=4).values&(q.occ==2).values; print(' ',a)
    for n,m in [('all',o|~o)]+[(n,q.pos.isin(ps).values) for n,ps in WHO]+[('short, in the hole',(q.short&(q.sdir<-15)).values),('short, nearer',(q.short&(q.sdir>=-15)).values)]: x,y=m&o,m&b; e=(p*(1-p))[x].sum()**.5; e2=(t*(1-t))[y].sum()**.5; c3=(q.choice==3).values[y].sum(); print('    %-20s %5d %5.1f %5.1f (%.1f) %+.1f | %4d %5.1f %+.1f'%(n,x.sum(),100*go[x].mean(),100*p[x].mean(),100*e/x.sum(),(go[x].sum()-p[x].sum())/e,c3,t[y].sum(),(c3-t[y].sum())/e2))
print('\n3. THE RUNNERS\' GOING RATES, 10th 50th 90th percentile, beside chance alone (one shared habit by slice, 1,000 drawn leagues)'); R=np.random.default_rng(5)
def rates(q,w,k):
    q=q.assign(p0=habit(q)); q=q[q.groupby(w).go.transform('size')>=k]; i=np.unique(q[w],return_inverse=True)[1]; n=np.bincount(i); f=lambda y:np.percentile(100*np.bincount(i,y)/n,[10,50,90]); D=np.array([f((R.random(len(q))<q.p0.values)*1.) for _ in range(1000)]); o=f(q.go.values); return '%3d runners: %s | chance alone %s; as wide in %.1f of 100'%(len(n),f1(o),f1(D.mean(0)),100*((D[:,2]-D[:,0])>=o[2]-o[0]).mean())
mp['wy']=mp.who2*1e4+mp.y; print('  MLB, three seasons together, 15 chances or more: '+rates(mp,'who2',15))
for k in (15,8): print('  a runner\'s one season, %d chances or more'%k); print('    MLB       '+rates(mp,'wy',k)); [print('    %-9s '%a+rates(two(Q[a]).assign(sl=lambda d:np.clip(np.digitize(d.sp,E)-1,0,9),cell=lambda d:np.where(d.P,10+np.clip(d.sl,2,8),d.sl)),'who2',k)) for a in A]
print('  an arm\'s rule put on MLB\'s own runners\' own balls (their direction, their speed; no clock: it moves no share), 15 or more, 1,000 leagues drawn')
v=mp[mp.v.notna()].copy(); v=v[v.groupby('who2').go.transform('size')>=15]; i=np.unique(v.who2,return_inverse=True)[1]; n=np.bincount(i); q=v.assign(sdir=v.dir,judge=.14)
for a in N: x=base(q,N[a]); D=np.array([np.percentile(100*np.bincount(i,(R.random(len(v))<sg(x+(N[a]['br']*1.45*R.normal(0,1,len(n))+N[a]['own']*R.normal(0,1,len(n)))[i]))*1.)/n,[10,50,90]) for _ in range(1000)]); print('    %-9s %d runners: %s (sd %s)'%(a,len(n),f1(D.mean(0)),f1(D.std(0))))
print('\n4. WHO HAS IT, BY SIDE, second alone: goes of 100 (error); * more than two of the pair\'s errors from MLB; weight: that cell\'s share of the side')
def cells(q,own):
    o={}; t=q.assign(own=own)
    for s,m in (('front',t.sp<=0),('behind',t.sp>0)):
        for n,ps in WHO: k=t[m&t.pos.isin(ps)]; g=k.go.mean() if len(k) else np.nan; o[s,n]=(100*g,100*max(g*(1-g)/len(k),1e-6)**.5 if len(k) else np.nan,len(k)/m.sum(),len(k),100*k.own.sum()/max(k.go.sum(),1),100*(max(k.own.sum(),1))**.5/max(k.go.sum(),1))
    return o
M=cells(mp.assign(sp=mp.dir),mp.own); O={a:cells(two(Q[a]),((Q[a].choice==3)&(Q[a].end==0)).loc[two(Q[a]).index]) for a in A}
for k in M:
    if M[k][3]>=20: print('  %-7s %-17s MLB %5.1f (%.1f) weight %.2f | '%(k+(M[k][0],M[k][1],M[k][2]))+' | '.join('%s %5.1f (%.1f)%s %.2f'%(a,O[a][k][0],O[a][k][1],'*' if abs(O[a][k][0]-M[k][0])>2*np.hypot(O[a][k][1],M[k][1]) else ' ',O[a][k][2]) for a in A))
print('  the infielder\'s own outs of 100 who go')
for k in M:
    if M[k][3]>=20: print('  %-7s %-17s MLB %5.1f (%.1f) | '%(k+M[k][4:])+' | '.join('%s %5.1f (%.1f)%s'%(a,O[a][k][4],O[a][k][5],'*' if abs(O[a][k][4]-M[k][4])>2*np.hypot(O[a][k][5],M[k][5]) else ' ') for a in A))
for a in A:
    for s in ('front','behind'):
        L=[(n,O[a][s,n][0]-M[s,n][0]) for n,_ in WHO if M[s,n][3]>=20 and abs(O[a][s,n][0]-M[s,n][0])>2*np.hypot(O[a][s,n][1],M[s,n][1])]; up,dn=[x for x in L if x[1]>0],[x for x in L if x[1]<0]; print('  %-9s %-6s %s'%(a,s,'A PAIR THAT CANCELS: %s against %s'%(up,dn) if up and dn else 'no pair cancels (outside two errors: %s)'%L))
print('  the failed throw a season (scorer\'s count), by who: MLB pitcher and catcher 3.4, first 0, second .7, third .3, short 2.7 (643)')
for a in A: q=Q[a]; g=q[(q.occ==2)&(q.choice==3)&(q.nout==0)&(q.end!=0)&(q.m1>0)]; print('    %-9s %s | hole %.1f nearer %.1f'%(a,' '.join('%s %.1f (%.1f)'%(n,g.pos.isin(ps).sum()*K/len(S),max(g.pos.isin(ps).sum(),1)**.5*K/len(S)) for n,ps in WHO),(g.short&(g.sp<-15)).sum()*K/len(S),(g.short&(g.sp>=-15)).sum()*K/len(S)))
print('\n5. ROW BY ROW: %s less %s (error of the two together)'%tuple(A[:2])); one=lambda q:np.ones(len(q)); T=[bys(Q[a],one(Q[a])) for a in A[:2]]; r=[rows(Q[a],one(Q[a])) for a in A[:2]]; e=[se(t) for t in T]
for k in r[0]: d=r[0][k]-r[1][k]; ee=np.hypot(e[0][k],e[1][k]); print('  %-38s %5.1f (%.1f) | %5.1f (%.1f) | %+.1f (%.1f)%s'%(k,r[0][k],e[0][k],r[1][k],e[1][k],d,ee,'  <-- over two' if abs(d)>2*ee else ''))
