# fit3.py, and the strikes shrink the where error's middle as well as its spread (share^mu).   fit4.py CASE REC..   CASE D, E, F
import sys; case=sys.argv.pop(1); from fit3 import *
import fit3
def model(q,tn=tn):
    S1=1-FAST; m=(O['mean'].values+np.array(q[17:19])[S1]+np.array(q[19:21])[S1]*up)*np.array(q[:3])[s]**q[21]; A=np.array(q[5:7])[S1]; x=(tn-np.array(q[7:9])[S1])/80; R=O.reach.values*np.exp(np.array(q[9:17])[t]-A*x*x); S=O.sd.values*np.array(q[:3])[s]*np.array(q[3:5])[S1]
    return np.where(abs(tn)>80,1.,1-(ndtr((R-m)/S)-ndtr((-R-m)/S)))
fit3.model=model; fit3.LO[21]=0; fit3.HI[21]=1.5
B=[1,2,3,4,5,6,7,8]+list(range(9,17)); fr={'D':B+[21],'E':B+[17,18,19,20,21],'F':[1,2,3,5,6,7,8]+list(range(9,17))+[21]}[case]; x0=N0.copy(); x0[21]=.5
if case=='F':
    m0=model; model=lambda q,tn=tn:m0(np.r_[q[:4],q[3],q[5:]],tn); fit3.model=model
q,c=fit(fr,x0); print('=====',case,'cost %.0f'%c,np.round(q,3).tolist()); report('',model(q)); np.save('/root/w/q4_%s.npy'%case,q)
