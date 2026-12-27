# 7b2f2b: MLB's balls an outfielder had, hits and the ones he caught (nobody on, or a runner on first only), low (under 14) and high (14 to 28), from 7b2f2's low.pkl and high.pkl: hl.pkl, hh.pkl and their .f32 for field.js.   python3 -I inputs.py
import pandas as pd,numpy as np
for s,o in (('low','hl'),('high','hh')):
    d=pd.read_pickle('/root/w/%s.pkl'%s); d=d[d.b.isin([0,1])&d.h.between(0,3)&~d.err&(d.pos>=7)&d.v.notna()&((d.la<14) if s=='low' else (d.la<28))&~d.dgr&~d.fan].reset_index(drop=True); d.to_pickle('/root/w/%s.pkl'%o)
    d[['ev','la','p','aa','R','b','far','v']].assign(R=lambda x:1.-x.R).values.astype('f4').tofile('/root/w/%s.f32'%o); print(o,len(d),'hits',d.groupby('b').h.apply(lambda x:(x>0).sum()).to_dict())
