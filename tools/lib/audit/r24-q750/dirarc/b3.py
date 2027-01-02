import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from my import *
o=ours(); o=o[~o.high].reset_index(drop=True); ED=np.arange(12,49,3); o['k']=np.digitize(o.dep,ED)-1; o=o[o.bs>=50].reset_index(drop=True)
t=o.type.round().astype(int); o['slow']=t>2; o['inz']=(o.ins.abs()<.62)&o.z.between(1.75,3.25)
for nm,q in () and (('fast, well inside the zone',o[~o.slow&o.inz]),('fast, not',o[~o.slow&~o.inz]),('slow, well inside the zone',o[o.slow&o.inz]),('slow, not',o[o.slow&~o.inz])):
    print('%-26s n'%nm,[int((q.k==j).sum()) for j in range(12)]); print('   bs',T([q.bs[q.k==j].mean() for j in range(12)]),'| dvT',T([q.dvT[q.k==j].mean() for j in range(12)],'%+.2f'),'| SD of dvT',T([q.dvT[q.k==j].std() for j in range(12)],'%.2f'),'| dvT 90th',T([np.percentile(q.dvT[q.k==j],90) for j in range(12)],'%+.1f'),'| 10th',T([np.percentile(q.dvT[q.k==j],10) for j in range(12)],'%+.1f'))
# holding kind, speed (3 classes), side (3): the within-cell change 33-36 -> 45-48, weighted by the far step's cell counts
o['cell']=t*100+np.digitize(o.mph,[86,93])*10+np.digitize(o.ins,[-.304,.168]); a=o[o.k==7].groupby('cell')[['bs','hz','dvT','dv']].mean(); b=o[o.k==11].groupby('cell')[['bs','hz','dvT','dv']].mean(); w=o[o.k==11].groupby('cell').size(); d=(b-a).dropna(); w=w[d.index]
print('\nholding pitch type, speed class and side (weights of the 45-48 step): bs %+.2f, hz %+.2f, dvT %+.2f, timing %+.2f'%(tuple((d[c]*w).sum()/w.sum() for c in ('bs','hz','dvT'))+( ((d.dv-d.dvT)*w).sum()/w.sum(),)))
w2=o[o.k==7].groupby('cell').size()[d.index]; print(' same with the 33-36 step\'s weights: bs %+.2f, hz %+.2f, dvT %+.2f, timing %+.2f'%(tuple((d[c]*w2).sum()/w2.sum() for c in ('bs','hz','dvT'))+( ((d.dv-d.dvT)*w2).sum()/w2.sum(),)))
# the arc term alone as the engine writes it (no draw, no selection): timing loss by tm -> depth, for a fastball and a slow pitch
soft=lambda x:10*np.log1p(np.exp(x/10)); tmk=np.array([-76,-29,-23,-19,-15,-12,-10,-7,-5,-3,-1,2,4,6,9,12,15,19,24,31,78.]); dk=np.array([71.59,43.08,40.09,38.12,36.58,35.25,34.04,32.95,31.92,30.92,29.94,28.96,27.98,26.97,25.92,24.77,23.51,22.05,20.2,17.43,-5])
for i,nm in ((0,'fastball'),(1,'slow pitch')):
    tm=np.interp(np.arange(13.5,48,3),dk[::-1],tmk[::-1]); L=[.0998,.0998][i]*soft(tm-[-5.0054,-21.224][i]); Ea=[.0091,.0784][i]*soft([-20,0][i]-tm+[-5.0054,-21.224][i]); print(' engine arc alone, %s (depthMap depth, no reach): up %.2f less late and early ='%(nm,[2.4984,3.2088][i]),T([2.4984,3.2088][i]-L-Ea,'%+.2f'),'| peak at step',int(13.5+3*np.argmax(-L-Ea)))
