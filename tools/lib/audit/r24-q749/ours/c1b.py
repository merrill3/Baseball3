import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v749/ours'); from lib import *
d=load(); rng=np.random.default_rng(20270102); n=len(d['y'])
gs=np.where(np.isnan(d['gs']),np.log((1-rng.random(n))*(1-rng.random(n))),d['gs'])
P=physics(d,gs); r=d['route']; keep=d['high']==0; y=d['y']
paid=np.where(r>=3,d['ev'],np.maximum(20,P['ev'])); wr=d['ev']; la=d['la']
b=np.digitize(d['dep'],CUT); side=np.digitize(d['ins'],SC); foul=(r<6)&keep; fair=(r>=6)&keep; gl=r==1
def sh(num,den):
    a=[100*(num&(y==s)).sum()/(den&(y==s)).sum() for s in (631,632,633,634)]; return '%.2f (%.2f)'%(100*num.sum()/den.sum(),np.std(a,ddof=1)/2)
# C2: foul share by band
print('C2 ours foul of 100 touched by band:',' '.join(sh(foul&(b==j),keep&(b==j)) for j in range(6)))
for s,nm in ((2,'inside'),(1,'middle'),(0,'outside')): print('  ',nm,' '.join(sh(foul&(b==j)&(side==s),keep&(b==j)&(side==s)) for j in range(6)))
print('  foul share if glanced fouls are left out of both (other fouls / (other fouls + fair)):',' '.join(sh(foul&~gl&(b==j),keep&~gl&(b==j)) for j in range(6)))
print('  glanced of 100 touched by band:',' '.join(sh(foul&gl&(b==j),keep&(b==j)) for j in range(6)))
print('  backward (r2):',' '.join(sh(foul&(r==2)&(b==j),keep&(b==j)) for j in range(6)))
print('  foul by the lines / beaten down (r3-5):',' '.join(sh(foul&(r>=3)&(b==j),keep&(b==j)) for j in range(6)))
print('  route 7 (|sp|>45 not foul) of 100 touched by band:',' '.join(sh((r==7)&keep&(b==j),keep&(b==j)) for j in range(6)))
# C1: hard and la 10..40, la>=25
mid=(la>=10)&(la<40)
print('\nC1 ours, of ALL fouls in band: hard(paid)&la10..40 | of which glanced | hard&la>=25 | hard&la<-10')
for j in range(6):
    F=foul&(b==j); print('  band',j+1,sh(F&(paid>=95)&mid,F),'|',sh(F&gl&(paid>=95)&mid,F),'|',sh(F&(paid>=95)&(la>=25),F),'|',sh(F&(paid>=95)&(la<-10),F))
for s,nm in ((2,'inside'),(1,'middle'),(0,'outside')):
    F=foul&(side==s); print('  ',nm,sh(F&(paid>=95)&mid,F),'|',sh(F&gl&(paid>=95)&mid,F),'|',sh(F&(paid>=95)&(la>=25),F),'|',sh(F&(paid>=95)&(la<-10),F))
LB=[-91,-10,10,25,40,91]; EB=[0,70,85,95,105,200]
for nm,e in (('paid',paid),('as written',wr)):
    g=np.histogram2d(e[foul],la[foul],[EB,LB])[0]; print('ours fouls joint of 100 (%s): rows ev <70,70-85,85-95,95-105,105+; cols la <-10,-10..10,10..25,25..40,40+'%nm); print((100*g/g.sum()).round(2))
g=np.histogram2d(paid[foul&gl],la[foul&gl],[EB,LB])[0]; print('glanced only (paid), of 100 glanced'); print((100*g/g.sum()).round(2))
g=np.histogram2d(paid[foul&(r>=3)],la[foul&(r>=3)],[EB,LB])[0]; print('other fouls only, of 100 other'); print((100*g/g.sum()).round(2))
# what the fair balls of the same contact look like: fair balls with x in the glance zone
# hard fouls if glanced balls took the fair balls' foul chance instead: share of non-glanced touched (r>=3) that are foul, by band
print('\nif the glance rule were not there and glanced balls went foul as often as other struck balls of their band (by the lines):')
for j in range(6):
    m=keep&(b==j); ng=m&(r>=3); pf=(ng&(r<6)).sum()/ng.sum(); hf=(ng&(r<6)&(paid>=95)).sum()/(ng&(r<6)).sum(); print('  band',j+1,'foul-by-lines share of struck %.1f ; their hard share %.1f ; implied foul share of touched %.1f'%(100*pf,100*hf,100*pf))
# ev check of glanced paid vs written distribution
m=foul&gl; print('\nglanced: paid ev pct 10/50/90',np.percentile(paid[m],[10,50,90]).round(1),'written',np.percentile(wr[m],[10,50,90]).round(1),'| top-based ev over met.ev ratio pct',np.percentile((paid/wr)[m],[10,50,90]).round(2))
m=foul&(r>=3); print('other fouls ev pct 10/50/90',np.percentile(paid[m],[10,50,90]).round(1)); m=fair; print('fair ev pct 10/50/90',np.percentile(paid[m],[10,50,90]).round(1))
# noise of own slip draw: redo with other seed
for sd in (1,2):
    r2=np.random.default_rng(sd); g2=np.where(np.isnan(d['gs']),np.log((1-r2.random(n))*(1-r2.random(n))),d['gs']); p2=np.where(r>=3,d['ev'],np.maximum(20,physics(d,g2)['ev'])); print('slip redrawn seed',sd,': hard of fouls by band',[ '%.2f'%(100*(p2[foul&(b==j)]>=95).mean()) for j in range(6)])
