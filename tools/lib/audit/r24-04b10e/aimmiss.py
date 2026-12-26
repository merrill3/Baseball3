# How a pitcher's aim and balls go with the size of his misses, count group by count group, luck out (even games against odd): slopes on the scatter (ft a ft; balls a 100 pitches a tenth of a ft).   python3 -I aimmiss.py NAME=DIR,.. | NAME=FILE.f32,..
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib10e import *
def q(D):
    D=D.assign(k=grp(D.c)); a=D.groupby(['u','g','t','same','k']).agg(n=('x','size'),mx=('x','mean'),mz=('z','mean'),vx=('x','var'),vz=('z','var'),b=('v','mean')).reset_index(); a=a[a.n>=12]; a['far']=np.hypot(a.mx,a.mz-2.5); a['size']=np.sqrt(a.vx+a.vz)
    for v in ('far','size','b'): m=(a[v]*a.n).groupby([a.t,a.same,a.k]).transform('sum')/a.n.groupby([a.t,a.same,a.k]).transform('sum'); a[v]-=m
    f=lambda e:pd.Series({v:np.average(e[v],weights=e.n) for v in ('far','size','b')}|{'n':e.n.sum()}); return a.groupby(['u','g'])[['far','size','b','n']].apply(f),a.groupby(['u','g','k'])[['far','size','b','n']].apply(f)
def go(n,D):
    A,B=q(D); s=A['size'].unstack(); N=A.n.unstack().sum(axis=1)
    for lo,hi in ((300,1500),(1500,99999)):
        u=N.index[(N>=lo)&(N<hi)]; S=s.loc[u].dropna(); vs=np.cov(S[0],S[1])[0,1]; r=[]
        for k in range(5):
            e=B.xs(k,level='k')
            o=[]
            for v,m in (('far',1),('size',1),('b',.1)): z=e[v].unstack().reindex(S.index).dropna(); S2=S.loc[z.index]; c=(np.cov(z[0],S2[1])[0,1]+np.cov(z[1],S2[0])[0,1])/2; o.append(m*c/vs); 
            z=e['b'].unstack().reindex(S.index).dropna(); o.append(max(0,np.cov(z[0],z[1])[0,1])**.5); r.append('%s far %+.2f spread %+.2f balls %+.2f (sd %.2f)'%(G[k],*o))
        print('%-6s %d-%d (%d) scatter sd %.3f | '%(n,lo,hi,len(S),vs**.5)+' | '.join(r))
if __name__=='__main__':
    M=mlb(); b=balls(M); go('MLB',val(M,b))
    for a in sys.argv[1:]: n,x=a.split('='); go(n,val(again(x) if x.endswith('.f32') else played(x),b))
