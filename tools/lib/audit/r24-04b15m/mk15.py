# An arm: BASE's levers with 4b15's rule.   python3 mk15.py BASE.json OUT.json c=18.4,D=1.8,I=30,E=6.5,N=30.5,B=0,S=1.7,C=26[,core=.94][,FF=..,SL=.. (each type's own share, x)][,one=..,two=..,off=..]
import json,sys
a=json.load(open(sys.argv[1])); q={k:float(v) for k,v in (x.split('=') for x in sys.argv[3].split(','))}; g=q.get
F=a['SWING.fairShare']
for t in 'FF SI FC SL ST CU CH FS'.split(): F[t]=round(F[t]*g('core',1)*g(t,1),4)
for t in ('one','two','off'): F[t]=round(g(t,F[t]),4)
a.update({'SWING.pullAt0':-g('c'),'SWING.depthLine':{'per':g('D'),'at':30},'SWING.insidePull':g('I'),'SWING.sprayLA':g('S'),'SWING.sprayTop':g('St',g('S')),'SWING.sprayCap':g('C'),'SWING.sprayBase':g('B'),'BAT.sprayNoise':g('N'),'SWING.evPull':g('E'),'SWING.evPullAt':88})
T='FF SI FC SL ST CU CH FS'.split(); B=a['SWING.near']['by']
for t in T:   # x.FF: added to that type's own loss; l.FF: to its launch
    if 'x.'+t in q: B['loss'][t]=round(B['loss'][t]+q['x.'+t],4)
    if 'l.'+t in q: a['TYPE.%s.lift'%t]=round(a['TYPE.%s.lift'%t]+q['l.'+t],3)
if 'W' in q: a['SWING.topLoose']=g('W')
if 'at' in q: a['SWING.attack']=round(a['SWING.attack']+g('at'),3)
if 'L' in q: a['SWING.sprayAng']=g('L')
json.dump(a,open(sys.argv[2],'w'),indent=1)
