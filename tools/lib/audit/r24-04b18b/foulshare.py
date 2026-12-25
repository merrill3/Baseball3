# Fouls as a share of contact, by type and by strikes: MLB 2024 to 2026 beside arms.   SCR=.. PIT=.. python3 foulshare.py ARM SEED,SEED ..
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); a=sys.argv[1:]; sys.argv=sys.argv[:1]; T='FF SI FC SL ST CU CH FS'.split()
sys.path[:0]=[H+'/../r24-04b15m',H+'/../r24-04b19']
def line(n,t,f,s): print('%-5s all %.2f | '%(n,100*f.mean())+' '.join('%s %.1f'%(x,100*f[t==x].mean()) for x in T)+' | 0, 1, 2 strikes '+' '.join('%.1f'%(100*f[s==k].mean()) for k in(0,1,2)))
import importlib; L=importlib.import_module('lib15'); d=L.mlb([2024,2025,2026],False); d=d[d.whiff!=1]; line('MLB',d.t.astype(str).replace('KC','CU').values,(d.foul==1).values,d.strikes.values)
from lib19 import ours; import numpy as np
for i in range(0,len(a),2):
    q=ours(a[i],[int(s) for s in a[i+1].split(',')]); q=q[q.foul|q.inplay]; c=[k for k in('strikes','st','s') if k in q]; line(a[i],np.array(T)[q.t.values],q.foul.values,q[c[0]].values if c else np.zeros(len(q)))
    if not c: print(list(q.columns))
