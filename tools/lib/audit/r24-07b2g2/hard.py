# 7b2g2 part 2: exit speed's whole shape, squared up, hard flies, the spread between hitters. MLB | m9 on MLB's pitches (bench) | m9 and r1 in the seasons of the read. Fair balls.   python3 -W ignore hard.py [2026]
from g2 import *; M=real(); E=pd.read_pickle('/root/w/g2-bench%s.pkl'%YY[0]); S={'m9':played('m9'),'r1':played('r1')}; m=M[(M.c==2)&M.ev.notna()&M.la.notna()&(M.bat>=50)].copy(); MA=M[(M.c==2)&M.ev.notna()&M.la.notna()]; A={'MLB':MA,'bench':E[E.c==2],'m9':S['m9'][S['m9'].c==2],'r1':S['r1'][S['r1'].c==2]}; b5=np.r_[0,np.arange(40,121,5)]
for D in A.values(): D['sq']=D.ev/(1.23*D.bat+.2116*D.v); D['pull']=D.land
h=lambda x:100*np.histogram(np.clip(x,1,119.9),b5)[0]/len(x)
print('exit speed, of 100 fair, in bins from',b5); [print('  %-6s %s'%(n,T(h(D.ev)-(0 if n=='MLB' else h(MA.ev)),'%5.2f' if n=='MLB' else '%+5.2f')),' wrong %.2f'%wrong(D.ev,MA.ev,EB)) for n,D in A.items()]
Q9=[.02,.05,.1,.2,.3,.4,.5,.6,.7,.8,.9,.95,.98]; print('\npercentiles 2 5 10 20 .. 90 95 98'); [print('  %-6s %s'%(n,T(D.ev.quantile(Q9).values-(0 if n=='MLB' else MA.ev.quantile(Q9).values),'%6.1f'))) for n,D in A.items()]
def tb(lab,cuts):
    print('\n%s: exit 10 25 50 75 90, less MLB; 95 up; squared up; hard flies (95 up, 20 to 40) of 100 fair'%lab)
    for l,f in cuts:
        o=[]; 
        for n,D in A.items(): x=D[f(D)]; o.append((x.ev.quantile([.1,.25,.5,.75,.9]).values,100*(x.ev>=95).mean(),100*(x.sq.dropna()>=.8).mean(),100*((x.ev>=95)&x.la.between(20,40)).mean(),len(x)))
        r=o[0]; print('  %-22s MLB %s; %.1f %.1f %.1f | '%(l,T(r[0],'%.0f'),*r[1:4])+' | '.join('%s %s; %+.1f %+.1f %+.1f'%(n,T(q[0]-r[0],'%+.1f'),q[1]-r[1],q[2]-r[2],q[3]-r[3]) for n,q in zip(list(A)[1:],o[1:])))
tb('all',[('all',lambda D:D.ev>0)]); tb('kind',[(NT8[t],lambda D,t=t:D.t==t) for t in range(8)]); tb('hands',[(p,lambda D,i=i:D.pr==i) for i,p in enumerate(PR)])
tb('height',[('%.1f to %.1f'%(a,b),lambda D,a=a,b=b:D.z.between(a,b)) for a,b in ((0,1.6),(1.6,2.1),(2.1,2.6),(2.6,3.1),(3.1,3.6),(3.6,5))]); tb('side, ft inside',[('%.1f to %.1f'%(a,b),lambda D,a=a,b=b:D.ins.between(a,b)) for a,b in ((-2,-.8),(-.8,-.3),(-.3,.3),(.3,.8),(.8,2))])
tb('launch',[('%d to %d'%(a,b),lambda D,a=a,b=b:D.la.between(a,b)) for a,b in ((-90,-20),(-20,0),(0,10),(10,20),(20,30),(30,40),(40,50),(50,90))]); tb('bat speed',[('%d to %d'%(a,b),lambda D,a=a,b=b:D.bat.between(a,b)) for a,b in ((50,62),(62,67),(67,71),(71,75),(75,79),(79,95))])
print('\nof the most this swing can give (share kept): 5 10 25 50 75 90 95, and over .9, .95 of 100'); 
for n,D in A.items(): x=D[D.bat>=50].sq.dropna(); print('  %-6s %s | %.1f %.1f'%(n,T(x.quantile([.05,.1,.25,.5,.75,.9,.95]),'%.3f'),100*(x>.9).mean(),100*(x>.95).mean()))
print('  bat speed on fair balls 10 50 90, and on all swings: '+' | '.join('%s %s; %s'%(n,T(D[D.bat>=50].bat.quantile([.1,.5,.9]),'%.1f'),T(X[X.bat>=50].bat.quantile([.1,.5,.9]),'%.1f')) for (n,D),X in zip(A.items(),(M,E,S['m9'],S['r1']))))
def tr(x,c,least=100): g=x.dropna(subset=[c]).groupby(['yr','batter'])[c].agg(['mean','var','size']); g=g[g['size']>=least]; return np.sqrt(max(0,g['mean'].var()-(g['var']/g['size']).mean())),g['mean'].std()/np.sqrt(2*len(g))
print('\ntrue spread between hitters (error): exit speed | bat speed on fair balls | share kept x100 | 95 up of 100 | exit speed of the best half | of the worst half')
for n in ('MLB','m9','r1'):
    D=A[n].copy(); D['s1']=100*D.sq; D['h']=100.*(D.ev>=95); md=D.groupby(['yr','batter']).ev.transform('median'); D['hi']=D.ev.where(D.ev>=md); D['lo']=D.ev.where(D.ev<md); D['b1']=D.bat.where(D.bat>=50); print('  %-4s '%n+' | '.join('%.2f (%.2f)'%tr(D,c,l) for c,l in (('ev',100),('b1',100),('s1',100),('h',100),('hi',50),('lo',50))))
print('\nwhich swings make the exit speed wrong: the fit if that group alone had MLB\'s exit speeds (its share kept)'); rg=np.random.default_rng(1); e0=np.histogram(np.clip(MA.ev,30,119.9),EB)[0]/len(MA)
for lab,f,ed in (('side',lambda D:D.ins,[-9,-.8,-.3,.3,.8,9]),('height',lambda D:D.z,[-9,1.6,2.1,2.6,3.1,3.6,9]),('kind',lambda D:D.t,range(9)),('launch',lambda D:D.la,[-91,-20,0,10,20,30,40,50,91]),('hands',lambda D:D.pr,range(5))):
    for n in ('bench','m9','r1'):
        D=A[n]; o=[]
        g=lambda X:np.histogram(np.clip(X.ev,30,119.9),EB)[0]
        for a,b in zip(list(ed),list(ed)[1:]): i=(f(D)>=a)&(f(D)<b); j=(f(MA)>=a)&(f(MA)<b); y=(g(D[~i])+g(MA[j])/j.sum()*i.sum())/len(D); o.append(50*abs(y-e0).sum())
        print('  %-6s %-6s now %.2f: %s'%(lab,n,wrong(D.ev,MA.ev,EB),T(o,'%.2f')))
