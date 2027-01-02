import pandas as pd, glob, os
for f in ('/root/w/f.pkl','/root/w/h6/time.pkl','/root/w/h6/p1.pkl'):
    if not os.path.exists(f): print(f,'MISSING'); continue
    x=pd.read_pickle(f)
    if isinstance(x,(tuple,list)): print(f,'tuple of',len(x),[type(i).__name__ for i in x]); x=x[0]
    if hasattr(x,'columns'): print(f,len(x),'rows; columns:',list(x.columns))
fs=sorted(glob.glob('/root/w/bip/bip-*.csv')); print(len(fs),'csv files'); h=pd.read_csv(fs[0],nrows=0); print('csv columns:',list(h.columns))
