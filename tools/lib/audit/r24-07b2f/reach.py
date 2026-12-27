# (Set aside: our fielders and Savant's count the feet differently; offs.py replaces it.) 7b2f, 1.3 (causes B and C): outs of 100 by the feet an infielder had to go, the way and the speed; MLB's plays as Savant tracks them, beside MLB's balls through our field read the same way (toss.js).   python3 -W ignore reach.py NAME [POS]
from lib import *; n=sys.argv[1]; P=[int(x) for x in (sys.argv[2].split(',') if len(sys.argv)>2 else '3456')] if len(sys.argv)>2 else [3,4,5,6]
a=pd.read_pickle('/root/w/oaa.pkl'); a=a[(a.y<2026)&a.pos.isin(P)&(a.way!='Back')]; L=mlb(); L=L[L.y<2026]; o=ours(n,mlb()); o=o[(o.y<2026)&(o.r+1).isin(P)].copy()
t=np.degrees(np.arctan2(o.ix-o.sx,o.iy-o.sy)-np.arctan2(o.sx,o.sy)); t=(t+180)%360-180; o['way']=np.where(abs(t)<60,'Back',np.where(abs(t)>120,'In',np.where(t>0,'Lateral-1B','Lateral-3B')))
F=[-1,3,6,9,12,15,18,21,25,30,40]; g=lambda d:(100*d.out.astype(float)).groupby(pd.cut(d.ft,F,labels=False)).agg(['mean','size']).reindex(range(len(F)-1))
print(n,'positions',P,'| feet up to',F[1:]); s=lambda v,k='%5.0f':' '.join(k%x if x==x else '    .' for x in v)
for w in ('Lateral-3B','Lateral-1B','In'):
    for lo,hi in ((60,75),(75,85),(85,95),(95,103),(103,125)):
        A,Bq=[g(d[(d.way==w)&(d.ev>=lo)&(d.ev<hi)]) for d in (a,o)]; print('%-10s %3d-%3d MLB  %s  (%s)\n%-18s ours %s  (%s)'%(w,lo,hi,s(A['mean']),s(A['size']),'',s(Bq['mean']),s(Bq['size'])))
A,Bq=[d.way.value_counts(normalize=True).round(3).to_dict() for d in (a,o)]; print(A,Bq)
