# 7b2r5h part 5: four scratch seasons (or the verdict's six) beside the gates, each number with its error; and the reads.   SEEDS=104,105,106,107 python3 -W ignore told.py /root/w/r78 a7 g4 > out/told.txt
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2r5f']; D,AR_,G=sys.argv[1:4]; sys.argv=sys.argv[:1]; RF=os.environ.get('REF','a5')
import two; from two import *; import both,base
S=[int(x) for x in os.environ.get('SEEDS','104,105,106,107').split(',')]; M=both.mlb(); X={k:both.ours(k,S,D) for k in (AR_,RF,G)}
def t(d,k,f,o=False): d=d[d.kind==k]; d=d if f is None else d[f(d)]; return 100*(d.out.sum()/max(1,d.tried.sum()) if o else d.tried.mean()),(d.tried.sum() if o else len(d))
def er(d,k,f,o=False): v=np.array([t(d[d.seed==s],k,f,o)[0] for s in S]); p,n=t(d,k,f,o); return max(v.std(ddof=1)/len(S)**.5,np.sqrt(p*(100-p)/max(1,n)))
ot=lambda o:lambda d:d.outs==o; fl=lambda p:lambda d:d.pos==p; fo=lambda p:lambda d:(d.outs==0)&(d.pos==p)
print('THE GATES: MLB; '+AR_+' (error: the larger of four seasons\' and counting\'s); '+RF+'; room left to the gate, in errors')
for n,k,f,w,o in [('A1 home, none out','f3h',ot(0),5,0),('A1 home, one out','f3h',ot(1),5,0),('A2 home, left','f3h',fl(7),6,0),('A2 home, center','f3h',fl(8),6,0),('A2 home, right','f3h',fl(9),6,0),('A3 home, outs of tries','f3h',None,2,1),('A4 third, none out','f2t',ot(0),5,0),('A5 third, none out, left','f2t',fo(7),6,0),('A5 center','f2t',fo(8),6,0),('A5 right','f2t',fo(9),6,0),('open: third, one out','f2t',ot(1),5,0),('open: third, outs of tries','f2t',None,2,1)]:
    m,mn=t(M,k,f,o); u,_=t(X[AR_],k,f,o); e=er(X[AR_],k,f,o); d=u-m; z=(w-abs(d))/e; print('  %-26s %5.1f (luck %.1f) | %5.1f (%.1f) | %5.1f | %+.1f of %d | %.1f%s'%(n,m,np.sqrt(m*(100-m)/mn),u,e,t(X[RF],k,f,o)[0],d,w,z,'' if z>1 else '   <-- '+('OUT' if z<0 else 'WITHIN ITS ERROR')))
for k,n in (('s13','A6 first to third'),('s2h','A6 second to home'),('d1h','A6 first to home, double')): v=[t(X[AR_][X[AR_].seed==s],k,None)[0]-t(X[G][X[G].seed==s],k,None)[0] for s in S]; a,b=t(X[AR_],k,None),t(X[G],k,None); e=max(np.std(v,ddof=1)/len(S)**.5,np.sqrt(a[0]*(100-a[0])*2/a[1])); d=a[0]-b[0]; print('  %-26s less %s %+.1f (%.1f) of 3 | room %.1f errors'%(n,G,d,e,(3-abs(d))/e))
F=frame(); H=base.ours(S,D,AR_); H5_=base.ours(S,D,RF); H4=base.ours(S6,'/root/w/r77','a5')
print('\nREADS. Tries of 100, outs of 100 tries [outs]')
def q(d,f): x=d[f(d)]; return '%5d %5.1f %4.1f [%d]'%(len(x),100*x.went.mean(),100*x.o.sum()/max(1,x.went.sum()),x.o.sum())
nr=lambda d:d.s.between(-.6,.6)
for n,f in (('all',lambda d:d.s>-99),('runner under 27 ft/s',lambda d:d.v<27),('27 to 28.3',lambda d:(d.v>=27)&(d.v<28.3)),('28.3 up',lambda d:d.v>=28.3),('fast, 0 to .3 s to spare',lambda d:(d.v>=28.3)&d.s.between(0,.3)),('slow, 0 to .3 s',lambda d:(d.v<27)&d.s.between(0,.3)),('across, within .6 s',lambda d:(d.ang>=60)&(d.ang<90)&nr(d)),('nearly straight in, within .6',lambda d:(d.ang<30)&nr(d)),('caught 220 to 260 ft',lambda d:d.far.between(220,260)),('260 to 300',lambda d:d.far.between(260,300)),('left',lambda d:d.pos==7),('center',lambda d:d.pos==8),('right',lambda d:d.pos==9)): print('  %-30s MLB %s | %s %s | '+RF+' %s'%(n,q(F,f),AR_,q(H,f),q(H5_,f)))
from dist import prb,inside
for n,d in (('MLB',F),(AR_,H),(RF,H5_)): d=d.assign(D3=np.hypot(d.x,d.y_)); print('  the choice, %-6s: half go at %+.2f, width %.2f, inside bands of distance %.2f'%(n,*prb(d.s.values,d.went.values*1.),inside(d,np.digitize(d.D3,(220,240,260,280,300)))))
E=(-9,-.2,.2,.4,.8,9); bd=lambda d:' '.join('%.0f'%(100*x/d.o.sum()) for x in np.histogram(d.s[d.o.values.astype(bool)],E)[0]); rg=np.random.default_rng(2)
def ks(a,b): # two sets of outs' places as lines: largest gap and mean squared gap, against shuffles
    f=lambda u,v:(lambda g,z:(np.abs(z).max(),(z*z).mean()))(np.r_[u,v],np.searchsorted(np.sort(u),np.r_[u,v],side='right')/len(u)-np.searchsorted(np.sort(v),np.r_[u,v],side='right')/len(v)); o=f(a,b); w=np.r_[a,b]; z=np.array([(lambda p:f(p[:len(a)],p[len(a):]))(rg.permutation(w)) for _ in range(4000)]); return o[0],(z[:,0]>=o[0]).mean(),(z[:,1]>=o[1]).mean()
m_=F.s[F.o.values.astype(bool)].values
for n,d in (('MLB',F),(AR_,H),('part A, six seasons',H4)): u=d.s[d.o.values.astype(bool)].values; print('  where the outs come, %-20s %s (%d outs)'%(n,bd(d),len(u))+('' if n=='MLB' else ' | against MLB\'s as one line: largest gap %.2f, by luck %.3f; the whole line %.3f'%ks(u,m_)))
