# fit3.py with one share of the where error for all types; the strikes also lengthen the reach (share^-nu); where the bat passes on fastballs by height, with a bend.   fit5.py CASE REC..   CASE G, H, I
import sys; case=sys.argv.pop(1); from fit3 import *
import fit3
def model(q,tn=tn):
    S1=1-FAST; m=O['mean'].values+FAST*(q[17]+q[18]*up+q[19]*np.maximum(0,up-.35)); A=np.array(q[5:7])[S1]; x=(tn-np.array(q[7:9])[S1])/80; k=np.array(q[:3])[s]; R=O.reach.values*np.exp(np.array(q[9:17])[t]-A*x*x)*(k/q[0])**-q[21]; S=O.sd.values*k*q[3]
    return np.where(abs(tn)>80,1.,1-(ndtr((R-m)/S)-ndtr((-R-m)/S)))
fit3.model=model; fit3.LO[21]=0; fit3.HI[21]=1.; B=[1,2,3,5,6,7,8]+list(range(9,17)); fr={'G':B+[17,18],'H':B+[17,18,19],'I':B+[17,18,19,21]}[case]; x0=N0.copy(); x0[21]=0 if case!='I' else .1
if __name__=='__main__':
    q,c=fit(fr,x0); print('=====',case,'cost %.0f'%c,np.round(q,3).tolist()); p=model(q); report('',p); np.save('/root/w/q5_%s.npy'%case,q)
    zz=[0,1.2,1.6,1.9,2.2,2.5,2.9,3.2,3.5,3.75,4,5]; b=np.digitize(O.z.values,zz); print('fast with two strikes by height',' '.join('%.1f:%.0f/%.0f(%d)'%(zz[i-1],100*OM[m].mean(),100*p[m].mean(),m.sum()) for i in range(1,12) for m in [ok&(g==0)&(s==2)&(b==i)]))
