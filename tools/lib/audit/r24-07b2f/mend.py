# 7b2f, 1.2: MLB's low balls with their directions put right. Written directions go to tracked ones by rank: outs and errors within batter's side and fielder, hits within side and speed. -> /root/w/lowT.pkl, .f32 (the direction holds at 110 ft or more).   python3 -W ignore mend.py
from lib import *; L=mlb(); A=pd.read_pickle('/root/w/oaa.pkl'); A=A[A.way!='Back'].copy(); q=np.random.default_rng(5); A['p']=np.degrees(np.arctan2(A.ix+7+q.uniform(-7.5,7.5,len(A)),A.iy-6.5+q.uniform(-7.5,7.5,len(A)))); A=A[A.p.abs()<45.2]; A['R']=A.side=='R'
L['w']=L.p; new=L.p.values.copy(); g=(L.la<10).values
def move(k,t):   # k: rows of L; t: tracked directions
    if k.sum()<40 or len(t)<40: return
    c=np.sort(L.w.values[k]); u=(np.searchsorted(c,L.w.values[k],'left')+np.searchsorted(c,L.w.values[k],'right'))/2/len(c); new[k]=np.quantile(t,u)
E=[0,80,95,130]
for R in (True,False):
    for a,b in zip(E,E[1:]):
        s=((L.R==R)&(L.ev>=a)&(L.ev<b)).values&g; t=A[(A.R==R)&(A.ev>=a)&(A.ev<b)]
        for p in (3,4,5,6): move(s&(L.pos==p).values&(L.h==0).values,t[(t.pos==p)&(t.hit==0)].p.values)
        move(s&(L.h>0).values,t[t.hit==1].p.values)
L['p']=new; d=L[g]; print('moved, mean degrees (+ toward right field), by side and who had it (hits: 0):'); print((d.p-d.w).groupby([d.R,np.where(d.h>0,0,d.pos)]).agg(['mean','size']).round(1).unstack(0).to_string())
L.to_pickle('/root/w/lowT.pkl'); L['ff']=np.where(g,110.,L.far); L[['ev','la','p','aa','R','b','ff']].assign(R=lambda x:1.-x.R).values.astype('f4').tofile('/root/w/lowT.f32')
