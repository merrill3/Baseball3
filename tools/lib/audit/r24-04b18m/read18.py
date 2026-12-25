# The cells of toss18.js beside MLB (state.md 507): doubles and triples by third of the field and by kind, homers, hits by kind, fouls.   SCR=.. python3 read18.py TOSS_DIR CELL,CELL..
import sys; sys.path.insert(0,__file__.rsplit('/',2)[0]+'/r24-04b15m'); from lib15 import *
K=np.array([0]*8+[1,2,3,4]); EV={'single':1,'double':2,'triple':3,'home_run':4}; m=mlb([2024,2025,2026]); R=[('MLB',m.la.values,m.pull.values,m.events.map(EV).fillna(0).values,m.ev.values,None)]
for c in sys.argv[2].split(','):
    a=np.fromfile(f'{sys.argv[1]}/{c}.bip','<f4').reshape(-1,18); q=a[a[:,0]==0,1:]; R.append((c,q[:,1],np.where(q[:,4]>0,q[:,2],-q[:,2]),K[q[:,5].astype(int)],q[:,0],100*a[:,0].mean()))
T=[('pull line',lambda p:p>=30),('middle',lambda p:abs(p)<30),('other line',lambda p:p<=-30)]; W=[('all',-91,91),('grounders',-91,10),('liners',10,25),('flies',25,50)]
print('%-34s'%''+''.join('%8s'%r[0] for r in R)); P=lambda n,f,d=1:print('%-34s'%n+''.join('%8.*f'%(d,f(*r[1:])) if f(*r[1:]) is not None else '%8s'%'' for r in R))
print('(noise of one cell on 114,000 balls: doubles .7 in all, .4 a third; the same balls in every cell, so changes are surer)'); P('fouled past the lines, % of met',lambda l,p,k,e,f:f)
for j,n in ((2,'doubles'),(3,'triples')):
    for w,a,b in (W if j==2 else W[:1]):
        P(f'{n} in 1,000, {w}',lambda l,p,k,e,f:1000*((k==j)&(l>=a)&(l<b)).mean())
        for t,g in T: P('   '+t,lambda l,p,k,e,f:1000*((k==j)&(l>=a)&(l<b)&g(p)).mean())
P('grounder hits 12-25 off middle, % 2B',lambda l,p,k,e,f:100*(k[(l>=-20)&(l<5)&(k>0)&(k<4)&(abs(p)>=12)&(abs(p)<25)&(e>=60)]==2).mean())
P('homers in 1,000',lambda l,p,k,e,f:1000*(k==4).mean()); P('   pulled 15+',lambda l,p,k,e,f:1000*((k==4)&(p>=15)).mean()); P('   other way 15+',lambda l,p,k,e,f:1000*((k==4)&(p<=-15)).mean()); P('   within 10 of a pole',lambda l,p,k,e,f:1000*((k==4)&(abs(p)>=35)).mean())
for w,a,b in W+[('pop-ups',50,91)]: P('hits in 1,000, '+w,lambda l,p,k,e,f:1000*(k[(l>=a)&(l<b)]>0).mean())
P('grounders 100+ mph, hits',lambda l,p,k,e,f:1000*(k[(l<10)&(e>=100)]>0).mean()); P('BABIP',lambda l,p,k,e,f:((k>0)&(k<4)).sum()/(k!=4).sum(),4)
for w,a,b in W[1:]: P('mean direction, '+w,lambda l,p,k,e,f:p[(l>=a)&(l<b)].clip(-50,50).mean()); P('   % within 10 of a line',lambda l,p,k,e,f:100*(abs(p[(l>=a)&(l<b)])>=35).mean())
