# 571, part 4c: the throw from the line. By its length, and man by man. (By his throwing hand: not done, no list of hands could be reached.)   python3 -W ignore hand71.py
from lib71 import *; 
q=get('g4x'); x=b2(q); x=x[(x.la<20)&x.ln]; ids=sorted(int(f) for f in x.fid.dropna().unique())
x['side']=np.where(x.p<0,'left','right'); x['DD']=x.groupby('id').D.transform('mean'); x['an']=x.groupby('id').ang.transform('mean')
z=x[x.la<10]
print('length of the throw, under 10, all years: '+' | '.join('%d to %d ft %s'%(a,b,show(z[z.DD.between(a,b,inclusive='left')])) for a,b in ((0,195),(195,215),(215,235),(235,320)))); print('degrees he turns, under 10: '+' | '.join('%d to %d %s'%(a,b,show(z[z.an.between(a,b,inclusive='left')])) for a,b in ((0,60),(60,90),(90,120),(120,180)) if z[z.an.between(a,b)].id.nunique()>40))
s=pd.read_pickle('/root/w9/sav2.pkl'); s=s[(s.p.abs()>=38)&(s.la<20)].copy(); kk=pd.read_pickle('/root/w9/k.pkl').drop_duplicates('ab')[['ab','fid']]; s=s.merge(kk,on='ab',how='left',suffixes=('','_k')); s['o']=s.tried-s.ours; f=s.groupby('fid').o.agg(['mean','size']); f=f[f['size']>=15]; v=s.o.var(); print('men with 15 or more such balls: %d; their mean miss spreads %.3f, luck alone %.3f'%(len(f),f['mean'].std(),np.sqrt((v/f['size']).mean())))
