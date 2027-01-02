import pandas as pd, sys
m=pd.read_pickle('/root/w/f48-MLB.pkl')
print(len(m)); print(list(m.columns)); print(m.dtypes.to_dict())
