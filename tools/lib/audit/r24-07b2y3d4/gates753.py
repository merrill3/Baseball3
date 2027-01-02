# 7b2y3d4 (753): gates (a), (b) and (c) of 751a as plan.md computes them, from rec753.js's counts.   SEEDS="699 700 701 702" D=/root/w/r753 python3 gates753.py > out/gates753.txt   (after play753.sh hit)
import json,os,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); S=[int(s) for s in os.environ['SEEDS'].split()]; D=os.environ['D']; A=('joined3','joined3n','y8','y8n'); J=lambda a,s,x:json.load(open('%s/%s-%d.%s'%(D,a,s,x)))
g3={(a,s):J(a,s,'g3') for a in A for s in S}; gd={(a,s):J(a,s,'gd') for a in A for s in S}
print('seasons',S,'\n\n(a) THE GAME IS WHOLE: games checked by type | problems'); ok=True
for a in A:
    for s in S: x=g3[a,s]; w=os.path.exists('%s/%s-%d/ok'%(D,a,s)); ok&=w and x['problems']==0; print('  %-8s %d %s | %d%s%s'%(a,s,x['games'],x['problems'],'' if w else ' | SEASON NOT WHOLE',' | all checks passed' if x['problems']==0 else ' | %s'%x['kinds']))
print('  (a)','PASS' if ok else 'FAIL')
K=['fumble','wild','feedUp','catch','dropOut','dropIn']
def b(a):
    n,c,d=[np.array([sum(gd[a,s].get(k,[0,0,0])[i] for s in S) for k in K],float) for i in range(3)]; q=np.array([sum(g3[a,s]['sq'].get(k,0) for s in S) for k in K]); p=c/n; se=np.sqrt(np.maximum(q/n-p*p,0)/(n-1)); y=np.array([[gd[a,s][k][1]/gd[a,s][k][0] for s in S] for k in K]); return n,p,se,d,y
print('\n(b) AS MANY ERRORS: chance a draw x1000 (error from the draws) | gap in errors | each season | drawn x1000')
R={a:b(a) for a in A}; worst=[]
for x,y in (('y8','joined3'),('y8n','joined3n'),('y8','joined3n'),('joined3','joined3n')):
    X,Y=R[x],R[y]; z=(X[1]-Y[1])/np.hypot(X[2],Y[2]); gate=x=='y8' and y=='joined3'; print('  %s against %s%s'%(x,y,' (THE GATE)' if gate else ' (a read)'))
    for i,k in enumerate(K): print('    %-8s %8.3f (%.3f) against %8.3f (%.3f) %+.2f'%(k,1000*X[1][i],1000*X[2][i],1000*Y[1][i],1000*Y[2][i],z[i])+(' | n %d, %d | %s ; %s'%(X[0][i],Y[0][i],' '.join('%.2f'%(1000*v) for v in X[4][i]),' '.join('%.2f'%(1000*v) for v in Y[4][i]))+('' if k=='feedUp' else ' | %.2f, %.2f'%(1000*X[3][i]/X[0][i],1000*Y[3][i]/Y[0][i])) if gate else ''))
    if gate: okb=bool((abs(z)<=3).all()); print('  (b)','PASS' if okb else 'FAIL','largest %.2f'%abs(z).max())
print('  the chances\' sum a season (a read): '+'; '.join('%s %.0f [%s]'%(a,np.mean(v),' '.join('%.0f'%t for t in v)) for a in A for v in [[sum(gd[a,s][k][1] for k in K) for s in S]]))
L=json.load(open(H+'/../r24-07b2y3d3/arms/y8.json')); B=L['ERR.bases']; P=L['ERR.steal']['p']
def lists(ks):
    t={}
    for k in ks:
        for c,v in g3[k]['draws'].items(): kd,o,s,i=c.split('|'); q=t.setdefault((kd,int(o),int(s)),{}); q[int(i)]=q.get(int(i),0)+v
    return t
def chi(t,reps=20000,seed=11):
    rng=np.random.default_rng(seed); obs=0.; sim=np.zeros(reps); cells=0
    for (kd,o,s),c in sorted(t.items()):
        p=np.array([e[0] for e in B[kd][o][s]]); n=sum(c.values()); ex=n*p; m=ex>=5; x=np.array([c.get(i,0) for i in range(len(p))])
        if m.any(): obs+=((x[m]-ex[m])**2/ex[m]).sum(); cells+=int(m.sum()); X=rng.multinomial(n,p/p.sum(),size=reps); sim+=((X[:,m]-ex[m])**2/ex[m]).sum(1)
    return sum(sum(c.values()) for c in t.values()),len(t),cells,obs,sim.mean(),(sim>=obs-1e-9).mean()
def steal(ks): d=[sum(g3[k]['den'].get('%d|bar0|live1'%c,0) for k in ks) for c in range(3)]; e=[sum(g3[k]['err'].get('%d|bar0|live1'%c,0) for k in ks) for c in range(3)]; return d,e,[(x-n*p)/np.sqrt(n*p*(1-p)) for x,n,p in zip(e,d,P)]
print('\n(c) THE DRAWN ENDINGS ARE THE TABLE\'S: draws, lists, cells with 5 expected, chi-square, a sound build\'s mean, simulated chance'); f=lambda t:'%d draws, %d lists, %d cells, %.1f for %.1f, chance %.3f'%chi(t)
t=lists([('y8',s) for s in S]); r=chi(t); print('  y8 (THE GATE) %d draws, %d lists, %d cells, %.1f for %.1f, chance %.4f'%r)
for s in S: print('    season %d: %s'%(s,f(lists([('y8',s)]))))
for k in ('fumble','wild','catch','dropOut','dropIn'): print('    %-8s %s'%(k,f({q:v for q,v in t.items() if q[0]==k})))
for o in (0,1): print('    %s: %s'%(('under two out','two out')[o],f({q:v for q,v in t.items() if q[1]==o})))
if json.load(open(H+'/../r24-07b2y3d3/arms/y8n.json'))['ERR.bases']==B: print('  y8n (a read) '+f(lists([('y8n',s) for s in S])))
mis={}
for s in S:
    for k,v in g3['y8',s]['mis'].items(): mis[k]=mis.get(k,0)+v
print('  the log shows the drawn ending: checked %d, ended the game %d, mismatches %s'%(r[0]-sum(g3['y8',s]['walk'] for s in S),sum(g3['y8',s]['walk'] for s in S),mis or 'none'))
for a in ('y8','y8n'):
    d,e,z=steal([(a,s) for s in S]); print('  steal errors, %s%s: '%(a,' (THE GATE)' if a=='y8' else ' (a read)')+'; '.join('%s %d of %d = %.2f for %.2f, %+.2f'%(n,x,m,100*x/m,100*p,q) for n,x,m,p,q in zip(('second, third empty','second, third taken','third'),e,d,P,z)))
    if a=='y8': okc=r[5]>=.02 and max(map(abs,z))<=3
for s in S: d,e,z=steal([('y8',s)]); print('    season %d: '%s+'; '.join('%d of %d %+.1f'%(x,m,q) for x,m,q in zip(e,d,z)))
print('  errors on a chance barred or dead: %d'%sum(v for s in S for k,v in g3['y8',s]['err'].items() if 'bar0|live1' not in k)); print('  (c)','PASS' if okc else 'FAIL')
