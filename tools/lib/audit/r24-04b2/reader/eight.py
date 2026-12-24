# Target 8 on sim.js's outputs.   python3 -I eight.py TARGETS.json TODAY,TODAY.. BUILD,BUILD..
import sys,json,numpy as np
J=json.load(open(sys.argv[1]));K=list(J['cells']);U=21.615
def rd(a):
    R=[json.load(open(f)) for f in a.split(',')];q=lambda f:sum(np.array([[c[f] for c in r] for r in x['cells']]).sum(0) for x in R);return q('x')/q('n'),U*q('h')/q('n')
t,p=rd(sys.argv[2]),rd(sys.argv[3]);Y=[np.array([J['cells'][k]['place'] for k in K]),U*np.array([J['cells'][k]['height'] for k in K])]
for i,n in enumerate(('place','height')):
    d=abs(p[i]-Y[i])-abs(t[i]-Y[i]);b=[j for j in range(80) if J['cells'][K[j]]['weight']>=.1];print('target 8,',n,'caught:',[(K[j],round(float(d[j]),2)) for j in b if d[j]>1] or 'none','; nearest:',[(K[j],round(float(d[j]),2)) for j in sorted(b,key=lambda j:-d[j])[:3]],'; over 2.5 in off:',[(K[j],round(float(p[i][j]-Y[i][j]),1)) for j in b if abs(p[i][j]-Y[i][j])>2.5])
