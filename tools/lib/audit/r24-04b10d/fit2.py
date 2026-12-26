# fit10d.py with the misses by height too (all swings, group x strikes x height row; misscount.py's two-strike gate), the strikes easing the timing's cost as well as the where error, and the fastball's centre kept near MLB's.   fit2.py REC..
import sys; from fit10d import *
ZR=np.array([.6,1.2,1.6,2.2,2.9,3.5]); MC=M.t.values*3+M.s.values; 
def hk(d): return (d.t.values*3+d.s.values)*7+np.digitize(d.z.values,ZR), (np.digitize(np.abs(d.in_.values),[.4,.83,1.2]))
a,xb=hk(M); f=a*4+xb; n=np.bincount(f,minlength=672); mr=np.bincount(f,M.miss.values.astype(float),672)/np.maximum(n,1); a,xb=hk(O); F=a*4+xb; ok=n[F]>40; OM=mr[F]; HK=I*7+np.digitize(O.z.values,ZR); HN=np.bincount(HK[ok],minlength=63)
def height(p): return np.where(HN>100,100*np.bincount(HK[ok],(p-OM)[ok],63)/np.maximum(HN,1),0)
def model(q):
    sk=np.array(q[:3]); A=np.array(q[3:5])[1-FAST]*np.array(q[15:18])[s]; c=np.array(q[5:7])[1-FAST]; R=O.reach.values*np.exp(np.array(q[7:15]))[t]; x=(tn-c)/80; R=R*np.exp(-A*x*x); S=O.sd.values*sk[s]; m=O['mean'].values
    return np.where(abs(tn)>80,1.,1-(ndtr((R-m)/S)-ndtr((-R-m)/S)))
def report(nm,p):
    show(nm,p,tn); C=curve(p); h=height(p)
    for i in range(9): print('     ',GN[i//3],i%3,'missed by direction',' '.join('%.0f/%.0f'%(100*a,100*b) for a,b in zip(MR[i],C[i])),'| by height, ours-MLB',' '.join('%+.0f'%v if k>300 else '.' for v,k in zip(h[i*7:i*7+7],HN[i*7:i*7+7])))
if __name__=='__main__':
    sub=np.sqrt(H); hs=np.sqrt(HN/np.add.reduceat(HN,np.arange(0,63,7)).repeat(7)); report('HU2 (its own timing + lean)',pmiss(O,tn,SH[s]))
    for nm,fr in (('strikes ease the where error only',[0,0,0]),('and the timing\'s cost',[1,0,1])):
        x0=np.array([.6,.45,.3,2,4,-8,3]+[0]*8+[1,1,1.]); free=np.array([1]*15+fr,bool); lo=np.where(free,-np.inf,0); lo=np.array([.05]*3+[.2,.2,-14,-10]+[-1]*8+[.3]*3); hi=np.array([2]*3+[12,12,10,15]+[1]*8+[3.]*3)
        def full(v): q=x0.copy(); q[free]=v; return q
        def res(v): q=full(v); p=model(q); return np.concatenate([2*(nine(p)-target),(all24(p)-T24)*.7,(100*sub*(curve(p)-MR)).ravel()*.5,height(p)*hs*.7,q[7:15]*20])
        r=least_squares(res,x0[free],bounds=(lo[free],hi[free]),diff_step=.01,x_scale=np.array([.1]*3+[1,1,5,5]+[.1]*8+[.2]*3)[free],max_nfev=20); q=full(r.x); print('=====',nm,'cost %.0f'%r.cost,'skill',np.round(q[:3],3),'A',np.round(q[3:5],2),'by strikes',np.round(q[15:],2),'centre',np.round(q[5:7],1),'reach',np.round(q[7:15],3)); report('',model(q)); np.save('/root/w/q2_%d.npy'%fr[0],q)
