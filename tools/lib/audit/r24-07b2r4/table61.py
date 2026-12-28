# 7b2r4 (561), part 1: every kind of play by the seconds our clocks leave him (fin0: the game's own numbers): tries of 100 and outs of 100 tries, all, by outs, by field, on the ground or in the air, by sprint speed, in front of him or behind.   python3 -I? -W ignore table61.py
import sys; sys.path.insert(0,'.'); from clock import *
q=plays(); q['m']=spare(q); q=q.dropna(subset=['m']); q.to_pickle('/root/w9/q.pkl'); B=[-9,-1.5,-1.2,-.9,-.6,-.3,0,.3,.6,.9,1.2,1.5,2,2.5,9]
def row(x,m=None):
    w=x.w; t=100*np.average(x.tried,weights=w); y=x[x.tried==1]; n=x.id.nunique(); o=100*np.average(y.out,weights=y.w) if len(y) and y.w.sum()>=20 else np.nan; return n,t,o
f=lambda r:'%5d %3.0f %s'%(r[0],r[1],'%4.1f'%r[2] if r[2]==r[2] else '   .')
for k in KIND:
    x=q[q.kind==k]; n,t,o=row(x); print('\n== %s: %d plays, %.1f tried, %.1f out of 100 tries. Seconds to spare on our clocks, 10 25 50 75 90: %s; those who tried %s; held %s; out %s'%(NAME[k],n,t,o,pc(x.m,x.w),*[pc(z.m,z.w) for z in (x[x.tried==1],x[x.tried==0],x[x.out==1])]))
    G=[('none out',x.outs==0),('one out',x.outs==1),('two out',x.outs==2),('left',x.pos==7),('center',x.pos==8),('right',x.pos==9)]+([('ground (under 10)',x.la<10),('air, under two',(x.la>=10)&(x.outs<2)),('air, two out',(x.la>=10)&(x.outs==2))] if k[0]!='f' else [('to 30 up',x.la<30),('30 to 45',x.la.between(30,45)),('45 up',x.la>45)])+[('slow, under 26',x.v<26),('26 to 28',x.v.between(26,28)),('fast, 28 up',x.v>=28)]
    print('  plays, tried, out of 100 tries, at'.ljust(22)+' '.join('%14s'%('%s to %s'%('' if a==-9 else a,'' if b==9 else b)) for a,b in zip(B[:-1],B[1:])))
    for nm,m in [('all',x.w>0)]+G:
        z=x[m]
        if z.id.nunique()<30: continue
        r=row(z); print('  %-19s'%nm+' '.join('%14s'%(f(row(c)) if c.w.sum()>=15 else '.') for c in [z[(z.m>a)&(z.m<=b)] for a,b in zip(B[:-1],B[1:])])+'  | all %s | spare %s'%(f(r),pc(z.m,z.w)))
