# 7b2g2 part 5: the stance on the bench, and 578a's jam on this m9 (what is left of it).  python3 -W ignore quick.py
from g2 import *; M=real(); E=pd.read_pickle('/root/w/g2-bench2024.pkl'); 
def bet(D,c,k=30):   # true spread between hitters of the mean, odd and even swings
    D=D[(D.c>0)&D[c].notna()&(D.bat>=60)]; X=np.c_[pd.get_dummies(D.t*4+D.pr).values.astype(float),D.v-88,D.gap,D.ins,D.z-2.4]; r=D[c].values-X@np.linalg.lstsq(X,D[c].values,rcond=None)[0]; D=D.assign(r_=r); D['h']=D.groupby('batter').cumcount()%2; g=D.groupby(['batter','h']).r_.agg(['mean','size']).unstack(); g=g[(g['size'].min(axis=1)>=k)]; return g['mean'].mean(axis=1), np.cov(g['mean'][0],g['mean'][1])[0,1]**.5
S={}
for n,D in (('MLB',M),('bench',E),('m9',played('m9'))): 
    if 'front' not in D: continue
    a,b=bet(D,'front'),bet(D,'ad'); j=pd.concat([a[0],b[0]],axis=1).dropna(); print('%-6s true spread between hitters: place %.2f in, direction %.2f deg; tie of the two %.2f (n %d hitters)'%(n,a[1],b[1],j.corr().iloc[0,1],len(j)))
