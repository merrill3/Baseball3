import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v754/mechanism'); from prep import *
rng=np.random.default_rng(754)
d=build(); N=len(d['route']); unit=d['unit']; z=d['zs']; E=d['E']; r=d['route']
# bat speed over own mean, as the checker's prep(): floor 50, 50+ swings, within 10
okb=np.isfinite(d['bs'])&(d['bs']>=50)&np.isfinite(d['ins'])&np.isfinite(d['z'])&np.isfinite(d['mph'])
mu=pd.Series(d['bs'][okb]).groupby(unit[okb]).agg(['mean','size']); m=np.full(unit.max()+1,np.nan); nn=np.zeros(unit.max()+1); m[mu.index.values]=mu['mean'].values; nn[mu.index.values]=mu['size'].values
dd=d['bs']-m[unit]; use=okb&(nn[unit]>=50)&(np.abs(dd)<=10); k=np.round(dd).astype('float')
fb=(d['kind']==0)&use
heart=fb&(np.abs(d['ins'])<=.558)&(d['z']>=1.83)&(d['z']<=3.17)&(d['st']<2)
v=np.digitize(d['mph'],[93,96]); grid=v*1e8+np.clip(np.floor(d['ins']/.25),-8,8)*1e6+np.clip(np.floor(d['z']/.25),0,20)*1e4+d['balls']*10+d['st']
touched=r>0
# pieces every swing needs
zA=np.where(touched,(d['spot']-(A['at']+A['per']*(d['out0']-30)-A['foot']*d['ins']-A['up']*(d['z']-2.4)))/A['sd'],rng.normal(0,1,N))
spot=A['at']+A['per']*(d['out0']-30)-A['foot']*d['ins']-A['up']*(d['z']-2.4)+A['sd']*zA; end=1/(1+np.exp(-(spot-A['end'][0])/A['end'][1]))
out1=d['dep']+H['back']
t_=d['type'].round().astype(int); aim=d['aim'].copy()
for ty in range(8):
    j=(t_==ty); 
    if (j&touched).sum(): aim[j&~touched]=np.nanmean(d['aim'][j&touched])
more=past_of(end,out1); wider=(1+A['wide']*end)
if __name__=='__main__':
    print('zA from spot among touched: mean %.3f sd %.3f ; end rebuilt max err %.5f ; out1 rebuilt max err %.4f ; hand over/meet all zero: %s ; sd of aim within fastball types %.3f'%(zA[touched].mean(),zA[touched].std(),np.nanmax(np.abs(end-d['end'])[touched]),np.nanmax(np.abs(out1-d['out1'])[touched]),bool(np.nanmax(np.abs(d['over'][touched]))==0 and np.nanmax(np.abs(d['meet'][touched]))==0),np.nanstd((d['aim']-aim)[touched&(t_<=2)]) if False else np.nanstd(d['aim'][touched&(t_==0)])))
# P(fair | touched, not glanced) table by depth and place (fastballs), routes 2..7
xb=lambda x: np.clip(np.floor((x+1)/.1),0,19).astype(int); db=lambda dep: np.clip(np.floor((dep-10)/3),0,14).astype(int)
ng=fb&(r>=2); TB=np.zeros((15,20)); TN=np.zeros((15,20)); np.add.at(TN,(db(d['dep'][ng]),xb(d['x'][ng])),1); np.add.at(TB,(db(d['dep'][ng]),xb(d['x'][ng])),(r[ng]>=6)*1.)
col=TB.sum(0)/np.maximum(TN.sum(0),1); PT=np.where(TN>=30,TB/np.maximum(TN,1),col[None,:])
def pfair(dep,x): return PT[db(dep),xb(x)]
def outcome(off=None,wide=None,reach=None,smul=1.0,K=None,gshift=None):
    off=d['woff'] if off is None else off; wide=d['wide'] if wide is None else wide; reach=d['reach'] if reach is None else reach
    miss=(np.abs(d['tm'])>SW['missMs'])|(np.abs(off)>reach)
    x,q=place(off,d['mean'],wide,reach,more,wider,d['usual'],aim,d['lk'],d['csd'],smul)
    pk=keep(x,K)
    if gshift is not None: pk=1/(1+np.exp(-(np.log(pk/(1-pk))+gshift)))
    pf=np.where(miss,0,pk*pfair(d['dep'],x)); pm=miss*1.
    return pm,1-pm-pf,pf,x,pk
ST=np.arange(-6,7)
def report(nm,pm,pfo,pf,full=True):
    P=np.column_stack([pm,pfo,pf])*100
    # heart cell by step
    hk=k[heart]; sh=np.array([[P[heart][hk==s,j].mean() for j in range(3)] for s in (-6,-3,0,3,6)])
    # slope per mph at the same pitch (3-inch grid + count), |d|<=6, fastballs
    i=fb&(np.abs(dd)<=6); c=pd.factorize(grid[i])[0]; nc=np.bincount(c); dm=dd[i]-(np.bincount(c,dd[i])/nc)[c]; sl=[]
    for j in range(3):
        y=P[i,j]; ym=y-(np.bincount(c,y)/nc)[c]; sl.append((dm*ym).sum()/(dm*dm).sum())
    print('%-46s slope/mph same pitch: miss %+.2f foul %+.2f fair %+.2f | heart -6,0,+6: miss %4.1f %4.1f %4.1f  foul %4.1f %4.1f %4.1f  fair %4.1f %4.1f %4.1f | all fb: %4.1f %4.1f %4.1f'%(nm,*sl,sh[0,0],sh[2,0],sh[4,0],sh[0,1],sh[2,1],sh[4,1],sh[0,2],sh[2,2],sh[4,2],*P[fb].mean(0)))
    return sl,sh
if __name__=='__main__':
    print('fastball swings used',int(fb.sum()),'heart cell',int(heart.sum()),'; corr(z,d) in heart %.3f, all fb %.3f ; sd of d in heart %.2f'%(np.corrcoef(z[heart],dd[heart])[0,1],np.corrcoef(z[fb],dd[fb])[0,1],dd[heart].std()))
    print('MLB target                                     slope/mph same pitch: miss +1.27 foul -2.30 fair +1.03 | heart -6,0,+6: miss  9.2   ..  17.0  foul 61.9   ..  32.4  fair 28.9   ..  50.7')
    rec=np.column_stack([(r==0),(r>0)&(r<6),(r>=6)])*1.
    report('ours, as recorded',rec[:,0],rec[:,1],rec[:,2])
    pm,pfo,pf,x0,pk0=outcome(); report('ours, port (glance and lines as chances)',pm,pfo,pf)
