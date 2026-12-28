# 7b2f6f (583), 5: where ours' extra balls through come from: past the infield of 1,000 low balls, by speed and by direction (degrees; whose side), every low ball, ours less MLB.   python3 -W ignore where.py ARMS.. [YEARS=2026]
import sys; A_=[a for a in sys.argv[1:] if '=' not in a]; sys.argv=[sys.argv[0],A_[0]]+[a for a in sys.argv[1:] if '=' in a]
from lib66 import *
q=pd.read_pickle('/root/w/q.pkl').drop_duplicates('ab').set_index('ab').q; E_=[0,70,85,98,130]; D_=[-46,-41,-34,-26,-18,-10,-4,4,10,18,26,34,41,46]; print(YR,'speeds',E_,'directions',D_)
def h(d,t=True): x=d[d.thru] if t else d; g=x.ab.map(q); return np.r_[np.histogram(x.ev,E_)[0],np.histogram(g,D_)[0]]*1000/len(d)
M=real(YR); M=M[M.ab.isin(q.index)]; b=h(M); k=lambda v,f:s4(v[:4],f)+' | '+s4(v[4:],f); print('MLB, balls  ',k(h(M,False),'%.0f')); print('MLB, through',k(b,'%.0f'),'= %.0f'%b[:4].sum())
for a in A_: o=toss(a,YR); z=h(o); print('%-6s less  '%a,k(z-b,'%+.0f'),'= %+.0f'%(z[:4].sum()-b[:4].sum()))
