# 7b2f10 (654), part 1: what the unlike count did to the other gate, MLB's plays run again (runs7.py): MLB's balls off the man's glove that an outfielder picked up were "had" there. Ours doesn't turn on that, so the reading moves by their weighed share alone: printed by man and years, of 100 of his plays 85 mph up. And the 66 cells: which fields they rest on.   run.py runs10.py
import sys; sys.argv=['x','v0-T','YEARS=2024,2025,2026']
from sec import *
m=mlbj(); m['ab']=m.game_pk*1000+m.at_bat_number; q=pd.read_pickle('/root/w/q.pkl'); m=m[m.ab.isin(q.ab)].drop_duplicates('ab'); bb=pd.read_pickle('/root/w/bb.pkl'); of=pd.Series(pd.read_pickle('/root/w/defl.pkl').of.values,bb.ab.values)[lambda s:~s.index.duplicated()]; m['of']=of.reindex(m.ab.values).fillna(False).values.astype(bool)&(m.st==1).values; ev=m.ab.values//1000%2==0
print('plays',len(m),'; the reading falls by, of 100: third short second')
for n,k in (('2024-25 even',m.y.isin((2024,2025))&ev),('2026',m.y==2026),('all three',m.y>0)): print('  %-13s %s'%(n,' '.join('%.2f'%(100*np.average(m.of[k&(m.pos==p)],weights=m.w[k&(m.pos==p)])) for p in (5,6,4))))
for l,h in ((0,5),(5,10),(10,15),(15,20),(20,99)): print('  feet aside %d to %d: %s'%(l,h,' '.join('%.2f'%(100*np.average(m.of[k],weights=m.w[k])) for p in (5,6,4) for k in [(m.pos==p)&(m.own.abs()>=l)&(m.own.abs()<h)])))
a=pd.read_pickle('/root/w/oaa.pkl'); print('listed plays: out or not is the list\'s own',a.out.value_counts().to_dict())
