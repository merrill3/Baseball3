# 7b2y3c (736): what is in MLB's missed catches, by base: who is charged, whether the official code names an assist and no throw (/TH), and what Savant's words call it. Counts only.   python3 -I -W ignore thin736.py > out/thin736.txt
import sys; sys.path.insert(0,'/root/w/m/tools/lib/audit/r24-07b2y3a')
from lib729 import *
M=mlb(); M=M[~M.bunt]; c=M[M.what.eq('catch')]; w=M[M.what.eq('wild')]
m=pd.read_pickle('/root/w/m645.pkl'); print('word columns kept:',[k for k in m.columns if k in('t','words','des')]); T=m[m.ev.notna()].reset_index(drop=True)
word=lambda i:(lambda s:'missed catch' if 'missed catch' in s else 'throwing' if 'throwing' in s else 'fielding' if 'fielding' in s else 'other error' if 'error' in s else 'no error word')(str(T.t[i]).lower()) if 't' in T else '?'
for b in (1,2,3,4):
    q=c[c.b1.eq(b)]; print('base %d: %d missed catches; charged to %s; Savant calls them %s | thrown away to this base %d, Savant: %s'%(b,len(q),{PN[int(k)]:int(v) for k,v in q.by.value_counts().items()},pd.Series([word(i) for i in q.index]).value_counts().to_dict(),w.b1.eq(b).sum(),pd.Series([word(i) for i in w[w.b1.eq(b)].index]).value_counts().to_dict()))
