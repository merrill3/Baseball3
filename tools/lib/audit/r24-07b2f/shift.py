# 7b2f: how far an infielder's out is written from Savant's tracked point (join.py's plays), by fielder, batter's side and written direction: out/shift.txt.   python3 -W ignore shift.py
import pandas as pd,numpy as np,os
j=pd.read_pickle('/root/w/j.pkl'); j=j[(j.out==1)&(j.mph>=60)&(j.launch_angle<10)&j.wp.notna()&(j.tp.abs()<50)&(j.wp.abs()<=48)].copy(); j['d']=j.wp-j.tp; j['lo']=np.minimum(np.floor(j.wp/6)*6,42).astype(int)
N={5:'3B',6:'SS',4:'2B',3:'1B'}; T=(('2024-25',j.y<2026),('2026',j.y==2026)); L='''# Written less tracked direction of an infielder's out, degrees (plus = written too far toward right field). To put a written out right: tracked = written - shift.
# Outs on low balls (launch under 10, 60 mph up) alone on their key in both files (join.py). lo, hi: the written direction (0 = second base, 45 = the first-base line). all = every direction together.
# shift is the mean, err its standard error, n the outs; "-" = under 50 outs, too few to use. Read by written direction, so it takes in the 15 ft grid's blur and pulls rare directions back toward the fielder's usual spot: right on average, not for one play.
# CARE: outs put right step by step bunch up too tightly: within a fielder and side their spread is 3.2 to 4.9 degrees, the tracked one 5.0 to 6.7. Use the steps for an average; for a map or a share by zone use the tracked points themselves (join.py).
# years side pos lo hi shift err n'''.split('\n')
def row(t,s,p,a,b,q): n=len(q); L.append('%-7s %s %s %4s %4s %6s %5s %6d'%(t,s,N[p],a,b,'%+.1f'%q.d.mean() if n>=50 else '-','%.2f'%(q.d.std()/n**.5) if n>=50 else '-',n))
for t,m in T:
    for s in 'RL':
        for p in N:
            q=j[m&(j.stand==s)&(j.pos==p)]; row(t,s,p,'all','all',q)
            for a in range(-48,48,6):
                if (q.lo==a).any(): row(t,s,p,a,a+6,q[q.lo==a])
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'out/shift.txt'),'w').write('\n'.join(L)+'\n'); print('\n'.join(L))
