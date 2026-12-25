# Deep balls caught for 100 by feet out, MLB beside tosses.   SCR=.. python3 deep.py BALLS NAME=TOSS.f32 ..
import sys,os; sys.path.insert(0,'tools/lib/audit/r24-04jb3'); from front import *
B=sys.argv[1]; b=pd.read_pickle(B+'.pkl').reset_index(drop=True); b['r']=np.fromfile(B+'.hang','<f4').reshape(-1,6)[:,0]; E=[250,280,310,325,340,355,370,385,400,415,440]; g=pd.cut(b.r,E); c=~b.events.isin(['single','double','triple','home_run','field_error']); n=g.value_counts(sort=False).values; m=c.groupby(g,observed=False).mean().values*100
print('feet     ',' '.join('%5d'%e for e in E[:-1])); print('balls    ',' '.join('%5d'%x for x in n)); print('MLB      ',' '.join('%5.1f'%x for x in m))
for a in sys.argv[2:]:
    k,f=a.split('='); t=toss(f).drop_duplicates('i').set_index('i').reindex(range(len(b))); u=(t.code<8).groupby(g,observed=False).mean().values*100; w=np.sqrt(((u-m)**2*n)[2:].sum()/n[2:].sum()); print(k.ljust(9),' '.join('%5.1f'%x for x in u),'| 310 up: rms %.1f mean %+.1f'%(w,((u-m)*n)[2:].sum()/n[2:].sum()),'| all: 2B %.2f 3B %.2f HR %.2f caught %.2f'%tuple(100*x for x in((t.code==9).mean(),(t.code==10).mean(),(t.code==11).mean(),(t.code<8).mean())))
