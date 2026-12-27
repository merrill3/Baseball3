# 7b2a: turn7.js's table as the steering rule's `turn`.   node turn7.js ['{"spin":true,..}'] | python3 turnfit7.py
import sys,numpy as np,json; from scipy.optimize import least_squares
L=[l.split('\t') for l in sys.stdin]; la=[int(a) for a,_ in L]; Z=np.array([[float(x) for x in b.split()] for _,b in L]); P=np.arange(-60,61,5.); i=np.abs(P)<=50
f=lambda x:(x[2:,None]*((P-x[0])/x[1])/np.sqrt(1+((P-x[0])/x[1])**2)-(Z-P))[:,i].ravel(); r=least_squares(f,[10,30]+[10]*len(la),loss='soft_l1'); print(json.dumps(dict(at=round(r.x[0],2),W=round(r.x[1],2),la=la,by=r.x[2:].round(2).tolist()))); print('worst miss %.1f, typical %.2f'%(np.abs(f(r.x)).max(),np.abs(f(r.x)).mean()),file=sys.stderr)
