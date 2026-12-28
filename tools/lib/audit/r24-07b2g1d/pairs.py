# 7b2g1d part 3: the bat's direction, ours less MLB's, touched balls, 10 25 50 75 90 by kind and hand pair (hitters' own differences and all), base and points.   python3 -W ignore pairs.py POINT.. [2026]
import os; os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); d=swings(400000 if Y[0]<2026 else 290000,Y,seed=13); write(d); i=(d.bat_speed>=50).values; pr=(~d.R)*2+(~d.same.astype(bool))*1; print('##',Y); W2=(d.c>0)&i&d.ad.notna()
for nm in ['base']+[a for a in sys.argv[1:] if a!='2026']:
    e=told(d,run({} if nm=='base' else setup(json.load(open('out/door-%s.json'%nm))),'pair')); o=[]; print(nm)
    for k in range(6):
        r=[]
        for p in range(4): u=i&(e.c>0)&(e.k==k)&(pr==p); v=W2&(d.k==k)&(pr==p); a=q5(e[u].ad.dropna())-q5(d[v].ad); r.append(a); o.append((v.sum(),*a))
        print('   %-10s %s'%(KD[k],' | '.join('%s %s'%(n,T(a,'%+5.1f')) for n,a in zip(('RvR','RvL','LvL','LvR'),r))))
    o=np.array(o,float); print('   size of the miss, all cells (rms):',T(np.sqrt((o[:,1:]**2*o[:,:1]).sum(0)/o[:,0].sum()),'%.2f'),'| 10 to 90 span less MLB: opposite hands %+.1f, own hand %+.1f'%tuple(np.average((o[:,5]-o[:,1])[[j for j in range(24) if j%2==z]],weights=o[[j for j in range(24) if j%2==z],0]) for z in (1,0)))
