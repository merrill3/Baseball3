# 7b2f14 (675), part 2: what makes a hit in ours once an infielder has reached it.   python3 -I -W ignore part2.py ARM
import sys; sys.path.insert(0,'.'); exec(open('read14.py').read()); A=sys.argv[1]; o=ours(A); N=len(o); T=1000/N
i=o.man>0; h=o.hit&i; race=h&(o.k==2)&(o.b==1); oth=h&(o.k==2)&(o.b!=1); K={'door':h&o.door,'knocked down':h&o.knock,'race lost at first':race,'try at another base failed':oth}; rest=h&~o.door&~o.knock&(o.k!=2)
gd=np.where(o.g==1,o.up-o.T0>.01,o.dive==1); gf=np.where(o.g==1,o.feet,o.stran); got=np.where(gd,'dive',np.where(gf<8,'set','run')); o['got']=got   # his own once he makes a play; else the first man able to stop it
print('%s: infield hits %.2f of 1,000 low balls: '%(A,h.sum()*T)+'; '.join('%s %.2f (%.0f of 100)'%(k,v.sum()*T,100*v.sum()/h.sum()) for k,v in K.items())+'; none of these %d'%rest.sum())
print('  by season, of 1,000: '+'; '.join('%s %s'%(k,' '.join('%.1f'%(1000*v[o.s==s].mean()) for s in SEEDS)) for k,v in K.items()))
e=o.err&i; f=e&(o.g==0)&(o.k==3); w=e&(o.g==1)&(o.k==3); print('errors %.2f: fumble %.2f, wild throw %.2f, other (a dropped liner, a relay) %.2f'%(e.sum()*T,f.sum()*T,w.sum()*T,(e&~f&~w).sum()*T))
print('knocked down in the air (no stop on the ground) %.2f; on a dive %.2f'%((h&o.knock&(o.st<0)).sum()*T,(h&o.knock&(o.dive==1)).sum()*T))
p=(o.k==2)&i
print('\nthe race at first after a clean pickup, throws and carries to first: seconds the runner had (runner less ball: + is an out), 10 50 90')
for t,s in (('all',p&(o.b==1)),('hits',race),('hits, soft',race&(o.ev<85)),('hits, hard',race&(o.ev>=85))): print('  %-12s %6.1f of 1,000 | %s'%(t,s.sum()*T,pct(o.margin[s])))
print('  hits by the runner\'s lead: '+'; '.join('%s %.2f'%(n,(race&(-o.margin>=a)&(-o.margin<b)).sum()*T) for n,a,b in (('behind (a close one given)',-9,0),('0 to .1',0,.1),('.1 to .3',.1,.3),('.3 to .6',.3,.6),('.6 up',.6,99))))
print('  hits by who and how he got there, of 1,000: '+'; '.join('%s %s'%(n,' '.join('%s %.2f'%(g,(race&(o.man==m)&(o.got==g)).sum()*T) for g in ('set','run','dive'))) for m,n in ((1,'pitcher'),(2,'catcher'),(3,'first'),(4,'second'),(5,'third'),(6,'short'))))
print('\nfrom the stop to the release to first, by how he got there: share of plays | seconds | of it: getting up, lost on the run, hands, hurry for the runner (medians) | feet he ran | hits of 100, the race alone')
o['rel']=o.up+o.ran+o.xfer-o.hurry-o.T0; z=p&(o.carry==0)
for g in ('set','run','dive'):
    for t,x in (('all',True),('hard',o.ev>=85),('soft',o.ev<85)): s=z&(o.got==g)&x; r=p&(o.got==g)&x; print('  %-5s %-5s %5.1f of 100 | %s | up %.2f run %.2f hands %.2f hurry %+.2f | %s | %.2f'%(g,t,100*s.sum()/z.sum(),pct(o.rel[s]),(o.up-o.T0)[s].median(),o.ran[s].median(),o.xfer[s].median(),o.hurry[s].median(),pct(o.feet[s]),100*race[r].sum()/r.sum()))
print('the throw to first by its length: plays | feet | seconds of flight | waits for the man covering, of 100 | margin | race hits of 100')
B=[0,60,90,110,130,150,400]
for a,b in zip(B,B[1:]): s=z&(o.thft>=a)&(o.thft<b); print('  %3d-%3d %5.1f of 100 | %s | %s | %.1f | %s | %.2f'%(a,b,100*s.sum()/z.sum(),pct(o.thft[s]),pct(o.tht[s]),100*(o['cov']>o.up+o.ran+o.xfer-o.hurry+o.tht)[s].mean(),pct((o.tb-o.t1)[s]),100*race[s].sum()/s.sum()))
print('\nby the man, hard, not a chop: throw\'s feet; margin at first 1 5 10 50 90; hits of 100 knocked, race, door')
for m,n in ((1,'pitcher'),(3,'first'),(4,'second'),(5,'third'),(6,'short')): c=(o.man==m)&(o.ev>=85)&(o.ls!='chop'); s=c&z; print('  %-7s %s | %s | %.2f %.2f %.2f'%(n,pct(o.thft[s]),pct((o.tb-o.t1)[s],(1,5,10,50,90)),*(100*(c&x).sum()/c.sum() for x in (o.knock&o.hit,race,o.door))))
c=i&(o.ev>=85)&(o.ls!='chop')&(o.sp=='slow'); print('\nSLOW RUNNER, HARD, NOT A CHOP: %d balls'%c.sum())
for g in ('set','run','dive'):
    s=c&(o.got==g)&o.k.between(1,3)&(o.st>=0); q=s&(o.k==2); print('  got there %-4s %5d balls: knocked down %d (%.2f of 100); picked up cleanly, a play made %d, hits %d (race %d, another base %d), %.3f of 100; margin at first 1 5 10 50: %s; fumbles and wild throws %.2f of 100'%(g,s.sum(),(s&o.knock).sum(),100*(s&o.knock).sum()/s.sum(),q.sum(),(q&o.hit).sum(),(q&race).sum(),(q&oth).sum(),100*(q&o.hit).sum()/max(q.sum(),1),pct((o.tb-o.t1)[q],(1,5,10,50)),100*(s&(o.k==3)).sum()/s.sum()))
print('  door %d (%.2f of 100); caught on the fly %d'%((c&o.door).sum(),100*(c&o.door).sum()/c.sum(),(c&(o.k==5)).sum()))
print('\nlost with a glove on it, by exit speed, of 100 balls an infielder had or that got by him (reading b): got by, knocked down; seconds from the bat 10 50 90')
for a,b in ((0,75),(75,85),(85,95),(95,105),(105,140)): s=(o.manb>0)&(o.manb!=2)&(o.ev>=a)&(o.ev<b); print('  %3d-%3d %.2f %.2f | %s'%(a,b,100*(s&(o.past>=0)).sum()/s.sum(),100*(s&o.knock).sum()/s.sum(),pct(o.stt[s&(o.st>=0)])))
s=o.door; print('\nthe door: balls %.1f of 1,000; hard %.1f; by man %s; a stop missed first %.1f'%(s.sum()*T,(s&(o.ev>=85)).sum()*T,' '.join('%s %.1f'%(n,(s&(o.man==m)).sum()*T) for m,n in ((3,'first'),(4,'second'),(5,'third'),(6,'short'))),(s&(o.past>=0)).sum()*T))
