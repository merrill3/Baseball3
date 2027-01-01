# part 1: 602's test (homer.py: park against park at a like ball) by direction, with its made worlds.   python -W ignore homerside.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2h6'); from lib6 import *
exec(open(HERE+'/homer.py').read().split("d=pd.read_pickle(")[0].replace('from lib6 import *',''),globals())
d=pd.read_pickle(TMP+'/pair.pkl'); d=d[(d.park!='COL')&(d.ev0>=90)&d.la0.between(18,42)&d.yard.between(320,430)].reset_index(drop=True); d['e']=d.yard; fl6=[fly(draws(d,60+s),'ho',parks=1,seed=60+s) for s in range(6)]
for n,m in (('all',d.p>-99),('other line, under -30',d.p<-30),('other gap',d.p.between(-30,-15)),('center',d.p.abs()<15),('pull gap',d.p.between(15,30)),('pull line, 30 up',d.p>=30),('pull line, launch 28 up',(d.p>=30)&(d.la0>=28))):
    R=[[],[]]
    for s,o in enumerate(fl6):
        x=d.assign(k=o.k1,h=o.hr1); base=(o.r-d.yard).clip(-60,60)
        for j,t in enumerate((0*o.r,4*o.hr1)): R[j].append(iv(x.assign(r=base+t)[m])[0])
    x=d.assign(k=d.park,h=d.hr*1.,r=d.B.clip(-60,60)); z=iv(x[m]); print('%-24s MLB %+5.2f (%.2f), n %d | made, nothing in %+.2f (%.2f); 4 ft in %+.2f'%(n,*z[:3],np.mean(R[0]),np.std(R[0],ddof=1),np.mean(R[1])),flush=True)
