# fit5.py's G, and with strikes the spread (J), the middle (K) or both (L) even out over places: what is far from the usual shrinks more. Fastballs' row printed fine.   fit6.py CASE REC..
import sys; case=sys.argv.pop(1); from fit3 import *
import fit3
M0=O['mean'].values; S0=O.sd.values; SB=np.array([S0[(g==i)].mean() for i in range(3)])[g]; MB=np.array([M0[(g==i)].mean() for i in range(3)])[g]; e2=np.array([0,.5,1.])
def model(q,tn=tn):
    S1=1-FAST; k=np.array(q[:3])[s]; mm=M0+FAST*(q[17]+q[18]*up); m=mm*np.exp(-q[19]*e2[s]) if case in 'KL' else mm; A=np.array(q[5:7])[S1]; x=(tn-np.array(q[7:9])[S1])/80; R=O.reach.values*np.exp(np.array(q[9:17])[t]-A*x*x); S=S0*k*q[3]*(S0/SB)**(-q[21]*e2[s])
    return np.where(abs(tn)>80,1.,1-(ndtr((R-m)/S)-ndtr((-R-m)/S)))
fit3.model=model; fit3.LO[21]=-1; fit3.HI[21]=2; fit3.LO[19]=-.5; fit3.HI[19]=2; B=[1,2,3,5,6,7,8]+list(range(9,17)); fr={'J':B+[17,18,21],'K':B+[17,18,19],'L':B+[17,18,19,21],'N':B}[case]; x0=N0.copy(); x0[21]=.3 if case in 'JL' else 0; x0[19]=.3 if case in 'KL' else 0
if __name__=='__main__':
    q,c=fit(fr,x0); print('=====',case,'cost %.0f'%c,np.round(q,3).tolist()); p=model(q); report('',p); np.save('/root/w/q6_%s.npy'%case,q)
    zz=[0,1.2,1.6,1.9,2.2,2.5,2.9,3.2,3.5,3.75,4,5]; b=np.digitize(O.z.values,zz); print('fast by height, MLB/HU2/this; mean, sd, reach'); 
    for w in (0,2): print('  ',w,' '.join('%.1f:%.0f/%.0f/%.0f (%.1f %.1f %.1f)'%(zz[i-1],100*OM[m].mean(),100*O.miss[m].mean(),100*p[m].mean(),M0[m].mean(),S0[m].mean(),O.reach[m].mean()) for i in range(1,12) for m in [ok&(g==0)&(s==w)&(b==i)]))
