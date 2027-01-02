import pandas as pd,numpy as np
j=pd.read_pickle('/root/w/j.pkl'); print(len(j), list(j.columns))
for c in ('ix','iy','sx','sy'):
    v=j[c].dropna(); print(c,'n',len(v),'share on whole numbers %.3f'%(v==v.round()).mean(),'mod 15 counts',np.bincount((v.round().astype(int)%15),minlength=15).tolist(),'unique',v.nunique(),'min %.0f max %.0f'%(v.min(),v.max()))
print('dup keys',j.duplicated(['game_pk','at_bat_number']).sum(), 'by year',j.groupby('y').size().to_dict(),'by pos',j.groupby('pos').size().to_dict())
print('ft (intercept distance for fielder) unique',j.ft.nunique(),'way',j.way.value_counts().to_dict())
