# 7b2g1i: arithmetic on tables already written. The place's steepness by side; the 63 pair gates without a cutoff.   python3 check8.py
import sys,io,contextlib,os; os.chdir('../r24-07b2g1h'); sys.path.insert(0,'.')
with contextlib.redirect_stdout(io.StringIO()): from check import *
O={'m4':'../r24-07b2g1e/out','m6':'../r24-07b2g1g/out','m7':'out','m8':'../r24-07b2g1i/out','m8b':'../r24-07b2g1i/out'}
if not os.path.exists(O['m4']+'/pairgates-m4.txt'): O['m4']='../r24-07b2g1g/out'
for p,d in O.items():
    f=d+'/side-%s.txt'%p
    if os.path.exists(f): r=np.array([v[1] for v in side(f).values()]); print('%-4s place slope less MLB: mean %+.2f, about the mean %.2f, over in %d of %d'%(p,r.mean(),r.std(),(r>0).sum(),len(r)))
for y in ('','2026'):
    for p,d in O.items():
        a=pg(d+'/pairgates-%s%s.txt'%(p,y)); a.pop(('change','LvL'),None); X=np.array(list(a.values())); print('%-4s %-4s all kinds by pair (change LvL out): rms miss 10 50 90 %s | with each percentile\'s league mean out %s | slow, other hand, 10th mean %+.2f'%(p,y or '24-5',(X**2).mean(0).__pow__(.5).round(2),X.std(0).round(2),np.mean([v[0] for k,v in a.items() if k[0] in('slider','curve','change') and k[1] in('RvL','LvR')])))
