# 7b2e: the rule's turn table with exit speed: by[launch] x (mph / ref[launch])^pow[launch]; at and W kept.   LEVERS=.. node turnev.js | python3 turnfit.py
import sys,numpy as np,json; from scipy.optimize import least_squares
T=json.load(open('../r24-07b2d/arms/g.json'))['SWING.steer']['turn']; P=np.arange(-60,61,5.); i=np.abs(P)<=50; R=[l.split('\t') for l in sys.stdin]; la=np.array([int(r[0]) for r in R]); ev=np.array([float(r[1]) for r in R]); Z=np.array([[float(x) for x in r[2].split()] for r in R])-P
v=(P-T['at'])/T['W']; h=v/np.sqrt(1+v*v); A=np.array([(z[i]@h[i])/(h[i]@h[i]) for z in Z]); print('turn fitted by launch (rows) and mph 70 80 90 100 110, table today at the end | worst miss'); L=sorted(set(la)); pw=[]; by=[]
for l in L: a=A[la==l]; e=ev[la==l]; b=np.polyfit(np.log(e/90),np.log(np.maximum(a,.05)),1); pw.append(b[0]); by.append(np.exp(b[1])); print('%4d'%l,' '.join('%5.1f'%x for x in a),'| at 90: %.2f, power %.2f'%(by[-1],pw[-1]),'| today %.2f'%np.interp(l,T['la'],T['by']),'| %.1f'%np.abs(Z[la==l][:,i]-a[:,None]*h[None,i]).max())
print(json.dumps(dict(la=[int(x) for x in L],by=[round(x,2) for x in by],pow=[round(x,2) for x in pw])))
