# fit2.py with the where error making room for the timing by its own share for fastballs and slow pitches, and (second) where the bat passes by height refitted beside it.   fit3.py REC..
import sys; from fit2 import *
up=O.z.values-2.55; SG=np.array([1.,1.,1.])
# q: 0-2 strikes' shares; 3,4 share of the where error fast, slow; 5,6 timing's cost fast, slow; 7,8 centre; 9-16 reach by type; 17-20 where the bat passes: inches (fast, slow), inches a foot (fast, slow); 21 two strikes ease the timing's cost
N0=np.array([1.0338,.9013,.6459,.9,.6,1.2,4,-10,3]+[0]*8+[0]*4+[1.]); LO=np.array([.3]*3+[.2]*2+[0,0,-14,-10]+[-1]*8+[-3]*4+[.4]); HI=np.array([2]*3+[1.2]*2+[12,12,10,15]+[1]*8+[3]*4+[1.5])
def model(q,tn=tn):
    S1=1-FAST; m=O['mean'].values+np.array(q[17:19])[S1]+np.array(q[19:21])[S1]*up; A=np.array(q[5:7])[S1]*np.where(s==2,q[21],1); x=(tn-np.array(q[7:9])[S1])/80; R=O.reach.values*np.exp(np.array(q[9:17])[t]-A*x*x); S=O.sd.values*np.array(q[:3])[s]*np.array(q[3:5])[S1]
    return np.where(abs(tn)>80,1.,1-(ndtr((R-m)/S)-ndtr((-R-m)/S)))
def fit(free,x0=N0,nf=20):
    hs=np.sqrt(HN/np.add.reduceat(HN,np.arange(0,63,7)).repeat(7)); sub=np.sqrt(H); free=np.array(free)
    def full(v): q=x0.copy(); q[free]=v; return q
    def res(v): q=full(v); p=model(q); return np.concatenate([2*(nine(p)-target),(all24(p)-T24)*1.,(100*sub*(curve(p)-MR)).ravel()*.5,height(p)*hs*1.,q[9:17]*15,q[17:21]*1])
    r=least_squares(res,x0[free],bounds=(LO[free],HI[free]),diff_step=.01,x_scale=np.array([.1]*5+[1,1,5,5]+[.1]*8+[.3]*4+[.2])[free],max_nfev=nf); return full(r.x),r.cost
if __name__=='__main__':
    B=[1,2,3,4,5,6,7,8]+list(range(9,17))
    for nm,fr in (('A: shares and timing',B),('B: and the bat\'s height',B+[17,18,19,20]),('C: B, and two strikes ease the timing',B+[17,18,19,20,21])):
        q,c=fit(fr); print('=====',nm,'cost %.0f'%c,np.round(q,3).tolist()); report('',model(q)); np.save('/root/w/q3_%s.npy'%nm[0],q)
