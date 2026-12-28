# 7b2r5p step 1: why do our own plays in the air read asks +.15?   python3 -W ignore zero.py > out/zero.txt
import sys,os; sys.argv=['x']; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2r5n']
from first import *
O=pd.read_pickle('/root/w9/all-hb10.pkl'); O=O[O.kind=='s13'].set_index('id'); N=played('hb10','/root/w/r88'); N=N[(N.la>=10)&(N.outs<2)].copy()
for k in ('sk','steal','airm','t0','s0','v0','true','est','tp'): N['g_'+k]=O[k].reindex(N.id).values
def forced(x,half):   # the reader's clock with the start given
    y=x.copy(); y['airm']=np.where(half,9.,-9.); return margin(y)
if __name__=='__main__':
    m1,mh=forced(N,np.zeros(len(N),bool)),forced(N,np.ones(len(N),bool)); N['mg']=np.where(N.g_sk==3,mh,m1)
    def run_(x,t,s,v): r=x.assign(k=0); d=180-90-s; return t+expo(90+90-s-0*d,x.v.values,v,.74)+.33
    one=N.drop_duplicates('id').copy(); one['w']=1.; one['m']=one.g_true
    st=lambda d:d[d.g_steal==0]; print('all',N.id.nunique(),'standing',st(N).id.nunique(),'waits of 100 standing %.1f, reader %.1f'%(100*(st(one).g_sk==3).mean(),100*(st(N).half*st(N).w).sum()/st(N).id.nunique()))
    J=[];K=[]
    for n,f in (('standing',st),('all',lambda d:d)):
        for k,x,h in (('a the game\'s seconds',f(one),dict(S=.01,U=.34,E=.2)),('b reader, game\'s start',f(N).assign(m=f(N).mg),F_),('c reader as it is',f(N),F_)):
            if n=='all' and k[0]!='c': continue
            K+=[(n,k,z) for z in [None]+list(range(8))]; J+=[(D2(x),dict(h,d=0.),.2,z,S0) for z in [None]+list(range(8))]
        for q,g in (('went at once',2),('halfway',3)):
            if n=='standing': K.append((n,'b, '+q,None)); J.append((D2(f(N)[f(N).g_sk==g].assign(m=lambda x:x.mg)),dict(F_,d=0.),.2,None,S0)); K.append((n,'c, '+q,None)); J.append((D2(f(N)[f(N).g_sk==g]),dict(F_,d=0.),.2,None,S0))
    with Pool(4) as p: R=p.map(boot,J,2)
    for i,k in enumerate(K):
        if k[2] is None: e=[R[j][0]['a'] for j in range(len(K)) if K[j][:2]==k[:2] and K[j][2] is not None]; print('  %-9s %-28s [%d] tries %.1f outs %.1f | asks %+.3f %s'%(k[0],k[1],J[i][0].n,100*J[i][0].t.mean(),100*J[i][0].o.sum()/max(1,J[i][0].t.sum()),R[i][0]['a'],'(%.3f)'%np.std(e,ddof=1) if e else ''))
    e=(N.w*(N.mg-N.g_true)).groupby(N.id).sum(); s=O.sk.reindex(e.index); print('reader less game, seconds, game\'s start: at once %+.3f, halfway %+.3f'%(e[s==2].mean(),e[s==3].mean()))
    for lo,hi in ((-9,-1),(-1,0),(0,.5),(.5,1),(1,9)): t=O['true'].reindex(e.index); k=(s==2)&(t>=lo)&(t<hi); print('   at once, game\'s seconds %+.1f to %+.1f: %d plays, reader less game %+.3f'%(lo,hi,k.sum(),e[k].mean()))
