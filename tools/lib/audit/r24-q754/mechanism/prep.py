import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v754/mechanism'); from lib import *
import pandas as pd
W=SW['slow']; U=SW['push']; O=T['TIMING']['off']
def soft(x): return W['soft']*np.where(x/W['soft']>30,x/W['soft'],np.log1p(np.exp(np.minimum(x/W['soft'],30))))
def over0(y,i): return np.where(i==0,W['up'][0],W['up'][1])+y-W['tail']*np.maximum(0,-y-W['tip'])**W['bend']
def inv_over0(v,i):
    up=np.where(i==0,W['up'][0],W['up'][1]); y=v-up; lo=y.copy(); hi=y+60.0   # tail makes v lower than up+y, so y >= v-up
    bad=y< -W['tip']
    for _ in range(60):
        mid=(lo+hi)/2; f=over0(mid,i)-v; hi=np.where(f>0,mid,hi); lo=np.where(f>0,lo,mid)
    return np.where(bad,(lo+hi)/2,y)
def build():
    d=load(); n=len(d['route'])
    keepi=d['high']!=1
    d={k:v[keepi] for k,v in d.items()}; n=len(d['route'])
    t=d['type'].round().astype(int); i=np.where(t<=2,0,1); d['i']=i; d['kind']=np.where(t<=2,0,np.where(t>=6,2,1))
    unit=pd.factorize(d['y']*1e5+d['who']*2+d['R'])[0]; d['unit']=unit
    tm=d['tm']; fr=np.where(i==0,W['from'][0],W['from'][1]); bk=np.where(i==0,W['back'][0],W['back'][1]); la=np.where(i==0,W['late'][0],W['late'][1]); ea=np.where(i==0,W['early'][0],W['early'][1])
    Lt=la*soft(tm-fr)+ea*soft(bk-tm+fr)
    edge=np.maximum.reduce([np.abs(d['ins'])-.83,1.6-d['z'],d['z']-3.5])
    rc=W['reach']*np.maximum(0,edge+W['near'])**W['pow']; two=np.where(d['st']>=2,W['two'],0.)
    lost=Lt+rc+two
    # E per unit, direct: (dvT-dv)/Lt in the linear part (hand is 0 under joined3)
    nu=unit.max()+1; r=(d['dvT']-d['dv'])/np.where(Lt>0,Lt,1); ok=(Lt>1.0)&(d['dv']>0)
    med=pd.Series(r[ok]).groupby(unit[ok]).median(); E=np.ones(nu); E[med.index.values]=med.values
    z=(inv_over0(d['dv']/E[unit],i)+lost)/SW['batSd']
    d['E']=E[unit]; d['zs']=z; d['Lt']=Lt; d['lost']=lost
    return d
if __name__=='__main__':
    d=build(); z=d['zs']; unit=d['unit']
    cnt=np.bincount(unit); big=cnt[unit]>=200
    print('units',unit.max()+1,'swings',len(z))
    print('E (exp(.1 steady)) over units with 200+ swings: p5 %.3f p50 %.3f p95 %.3f ; sd of log E/.1 = %.2f'%(*np.percentile(d['E'][big],[5,50,95]),np.log(d['E'][big]).std()/.1))
    print('z recovered: mean %.3f sd %.3f (min(2.5,N(0,1)) has sd .993), share at cap (z>2.49) %.4f (theory .0062), p1 %.2f p99 %.2f, max %.3f'%(z[big].mean(),z[big].std(),(z[big]>2.49).mean(),*np.percentile(z[big],[1,99]),z[big].max()))
    # check push
    pr=np.minimum(U['top'],d['E']*over0(SW['batSd']*z-d['Lt'],d['i'])); e=np.abs(pr-d['push'])
    print('push rebuilt from z: median abs err %.3f, 90th %.3f, 99th %.3f mph'%(np.nanmedian(e),np.nanpercentile(e,90),np.nanpercentile(e,99)))
    # independence checks: corr z with woff-mean (scaled), with tm
    u=(d['woff']-d['mean'])/d['wide']; print('corr(z, |off-mean|/wide) %.4f ; corr(z, tm) %.4f ; corr(z, (off-mean)/wide) %.4f'%(np.corrcoef(z,np.abs(u))[0,1],np.corrcoef(z,d['tm'])[0,1],np.corrcoef(z,u)[0,1]))
    np.save(S+'/zs.npy',np.column_stack([z,d['E'],d['Lt'],d['lost']]))
