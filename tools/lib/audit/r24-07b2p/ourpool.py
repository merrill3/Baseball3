# 7b2p (552), paper after the tries: MLB's places against our own pitchers' draws (every league has the same), one lean for all; from the played seasons' own steps (NAMES), each kind's share and spread moved on paper. No season played.   python3 -W ignore ourpool.py NAME=arm.json ..
import sys,json,numpy as np,pandas as pd; from scipy.optimize import minimize; from shape52 import lean,P,KD,C,H
Z=json.load(open('/root/w/z.json')); M=pd.read_pickle('/root/w/v/g-mlb.pkl')['v']; W=json.load(open(H+'/out/widths.json')); D=[]
for a in sys.argv[1:]:
    n,f=a.split('='); L=json.load(open(f)); S=pd.read_pickle('/root/w/v/g-%s.pkl'%n)['x']['S']; D.append((L,S))
f2=lambda v:' '.join('%+.2f'%x for x in v)
for k in (2,3,4,5,7):
    T=np.array([M['step %s %d'%(KD[k],p)] for p in P]); w=np.array([W['step %s %d'%(KD[k],p)] for p in P]); X=[]
    for L,S in D: s=S[S.k==k]; z=lean(np.array([Z[str(i)][C[k]] for i in s.id//10000]),L['MOVE.lean']); X.append((s.s.values-(L['MOVE.share'][C[k]]-1)*s.A.values-L['MOVE.speedSd'][C[k]]*z,s.A.values,z,s.id.values%10000))
    g=lambda x:np.mean([np.percentile(r+(x[0]-1)*A+x[1]*z,P) for r,A,z,_ in X],0); L=json.load(open(H+'/arms/v3.json')); x0=[L['MOVE.share'][C[k]],L['MOVE.speedSd'][C[k]]]
    b=min((minimize(lambda x:(((g([x[0]/100,x[1]])-T)/w)**2).sum(),[100*x0[0]+d,x0[1]],method='Nelder-Mead') for d in (0,.1)),key=lambda o:o.fun).x; b=[round(b[0]/100,4),round(b[1],2)]
    by=lambda x:[np.abs((np.percentile((r+(x[0]-1)*A+x[1]*z)[y==s],P)-T)/w).max() for r,A,z,y in X[-1:] for s in np.unique(y)]
    print('%-8s now %.4f %.2f: less MLB %s, farthest %.2f of its width | fitted to our draws %.4f %.2f (middle moves %+.2f mph): %s, farthest %.2f'%(KD[k],*x0,f2(g(x0)-T),np.abs((g(x0)-T)/w).max(),*b,(b[0]-x0[0])*94.4,f2(g(b)-T),np.abs((g(b)-T)/w).max()))
