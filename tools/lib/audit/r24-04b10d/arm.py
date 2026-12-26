# Writes the lever file from a fitted case: HU2 with 4b10d's levers beside it.   arm.py HU2.json q.npy TYPES.json OUT.json [LEANX]     TYPES.json: today's TYPE[t].reach
import sys,json,numpy as np
T='FF SI FC SL ST CU CH FS'.split(); a=json.load(open(sys.argv[1])); q=np.load(sys.argv[2]); R=json.load(open(sys.argv[3])); f=lambda x,n=4:round(float(x),n)
L=np.array([[-2.4,1.2,3.3],[-2.8,.6,2.6],[-4.5,-1.0,1.8],[-4.5,-4.0,-.6]])/.92; a['TIMING.wait']=[[f(v,2) for v in r] for r in L-float(sys.argv[5] if len(sys.argv)>5 else -.05)]
a['SWING.mistime']={'cost':[f(q[5]),f(q[6])],'at':[f(q[7],2),f(q[8],2)]}; a['SWING.pass']={'mid':f(q[17]),'slope':f(q[18]),'floor':f(q[19])}
for i,k in enumerate(('noStrike','oneStrike','twoStrike')): a['SWING.'+k]=f(q[i]*q[3])
for i,t in enumerate(T): a['TYPE.%s.reach'%t]=f(R[t]*np.exp(q[9+i]))
json.dump(a,open(sys.argv[4],'w')); print({k:v for k,v in a.items() if k[:4] in('TIMI','SWIN','TYPE')})
