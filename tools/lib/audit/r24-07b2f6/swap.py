# 7b2f6h (594): MLB's rows with the rule's starts: V on the written line, VE on Savant's. Run after same.py MAKE.   python3 -W ignore swap.py
import pandas as pd,numpy as np
m=pd.read_pickle('/root/w/same.pkl'); q=pd.read_pickle('/root/w/q.pkl'); i=pd.Series(np.arange(len(q)),q.ab).groupby(level=0).first()[m.ab].values
X=np.fromfile('/root/w/q.f32','f4').reshape(-1,7)[i]; S=np.fromfile('/root/w/st-F.f32','f4').reshape(-1,16)[i]; E=np.fromfile('/root/w/E.f32','f4').reshape(-1,7)
X.tofile('/root/w/V.f32'); S.tofile('/root/w/stV.f32'); E.tofile('/root/w/VE.f32'); S.tofile('/root/w/stVE.f32')
