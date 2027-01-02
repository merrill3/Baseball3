import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v755/turn')
from lib import *
m,o=load('mlb'),load('ours'); M,U=prep(own(m)),prep(own(o))
z6=np.percentile(M.z.values,[100/6*i for i in range(1,6)]); x3=np.percentile(M.ins.values,[100/3,200/3])
for q in (M,U): q['C']=((q.c.values*6+np.digitize(q.z.values,z6))*3+np.digitize(q.ins.values,x3)); q['z3']=np.digitize(q.z.values,z6)//2
def wC(q,mix,key='C',lo=2,hi=6,least=5):
    r=q[np.isfinite(q.u.values)&np.isin(q.s.values,(lo,hi))]; n=r.groupby([key,'s']).size().unstack(fill_value=0); ok=n.index[(n[lo]>=least)&(n[hi]>=least)]
    W=(mix.groupby(key).size()/len(mix)).reindex(ok); r=r[np.isin(r[key].values,ok)]; nn=n.loc[ok]
    w=W.reindex(r[key].values).values/np.where(r.s.values==lo,nn[lo].reindex(r[key].values).values,nn[hi].reindex(r[key].values).values); return r,w/W.sum()
for n,q in (('MLB',M),('ours',U)):
    for t,sel in (('all',None),('low third',0),('mid third',1),('high third',2)):
        qq,mx=(q,M) if sel is None else (q[q.z3.values==sel],M[M.z3.values==sel])
        r,w=wC(qq,mx); o_=[]
        for j in (2,6):
            k=r.s.values==j; v=r.u.values[k]; z=w[k]/w[k].sum(); p=wquant(v,z,[5,10,25,50,75,90,95]); md=p[3]
            up=np.sqrt((z*(v-md)**2)[v>md].sum()/z[v>md].sum()); dn=np.sqrt((z*(v-md)**2)[v<md].sum()/z[v<md].sum())
            o_.append('quantiles 5..95 %s | rms above the median %.1f, below %.1f | fouls 25 up of read %.1f, fair of read %.1f'%(' '.join('%.0f'%x for x in p),up,dn,100*z[(r.res.values[k]==1)&(r.la.values[k]>=25)].sum(),100*z[r.res.values[k]==2].sum()))
        print('  %s, height and side held, %s:\n     -4: %s\n     +4: %s'%(n,t,o_[0],o_[1]))
