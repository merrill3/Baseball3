# 7b2g1 part 1.5: the mend's sizes. The slopes are read inside MLB's hitters (within.py) and not fitted; fitted here: how far out front each kind is met (near's shares), what a ms is worth by speed, the climb's level, the hitter's own lean.   python3 -W ignore fit46.py [SD]
from sim46 import *; from scipy.optimize import least_squares
d=prep(pd.concat([ours('r2','104 105')])); m=real(); SD=float(sys.argv[1]) if len(sys.argv)>1 else 3.8
FIX=dict(per=1.49,foot=2.62,up=-.79,sd=SD,cper=.915,cup=2.45,cfoot=-2.0,cw=.68,path=1)
def stats(x):
    o=[]
    for R in (True,False):
        for k in range(6): e=x[(x.R==R)&(x.k==k)]; g=e.groupby(['batter','y']); n=g.front.transform('size'); w=np.sqrt(((e.front-g.front.transform('mean'))**2)[n>=15].mean()*(n[n>=15].mean())/(n[n>=15].mean()-1)); o.append([e.ad.mean(),e.front.mean(),e.aa.mean(),w,e.ad.std(),e.aa.std()])
    return np.array(o).reshape(2,6,6)
M=stats(m)
def unpack(v): return dict(FIX,by=list(v[:8]),G=v[8],pow=v[9],mean=v[10],cat=v[11],own=v[12])
def hit(x): return split(x,'ad',('k',),least=100)[0]
HM=np.mean([split(S(m,R),'ad',('k',),least=100)[0] for R in (True,False)])
def res(v,full=False):
    x=replay(d,unpack(v)); x=x[x.fair]; a=stats(x); h=hit(x)
    if full: return a,h,x
    w=np.array([2,1,1.5,2.]); return np.r_[((a-M).mean(0)[:,:4]*w).ravel(),(h-HM)*1.,(np.array(v[:8])*.12)]
if __name__=='__main__':
    v0=np.r_[.7,-.7,.8,2,2,2,2.5,2.5,1.1,2.5,-1.0,0.,2.]; s=least_squares(res,v0,diff_step=.03,max_nfev=9); v=s.x; q=unpack(v); print(json.dumps({k:([round(float(z),3) for z in y] if isinstance(y,list) else round(float(y),4)) for k,y in q.items()})); a,h,x=res(v,True); b=stats(d[d.fair].assign(ad=lambda z:z.ad+z.lean/C['bat'])); print('hitters\' own direction: MLB %.2f told %.2f'%(HM,h))
    for i,n in enumerate(('ad','front','aa','front within','ad sd','aa sd')): print('%-13s'%n,' || '.join('MLB %s base %s told %s'%(T(M[j,:,i],'%5.1f'),T(b[j,:,i],'%5.1f'),T(a[j,:,i],'%5.1f')) for j in (0,1)))
    json.dump(q,open('/root/w/q-%s.json'%SD,'w'))
