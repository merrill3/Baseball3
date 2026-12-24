# How far inside (toward the batter) pitches in the zone land, by type and side, in: the engine pulls inside pitches more.   python3 -I pull.py TARGETS.json OUT_DIR
import sys, json, numpy as np
J=json.load(open(sys.argv[1]));K=list(J['cells']);O=sys.argv[2];w=np.array([J['cells'][k]['weight'] for k in K]);M=np.array(json.load(open(O+'/mlbmap.json'))['map'],float)
m=lambda a:sum(np.array(json.load(open(f'{O}/s-{a}-{l}.json'))['map']) for l in(108,109)); mid=np.repeat([0,-2/3,0,2/3,0],5)*9.95; zone=np.array([1<=i//5<=3 and 1<=i%5<=3 for i in range(25)])
def f(A): A=A/A.sum(1)[:,None]*w[:,None]; sg=np.array([1 if '|same|' in k else -1 for k in K]); Z=A*zone; tot=float((Z*mid*sg[:,None]).sum()/Z.sum()); return tot,{t+' '+s:round(float((Z*mid*sg[:,None])[[i for i,k in enumerate(K) if k.startswith(f'{t}|{s}|')]].sum()/Z[[i for i,k in enumerate(K) if k.startswith(f'{t}|{s}|')]].sum()),1) for t in('FF','SI','SL','ST','CH') for s in('same','opp')}
for n,A in(('today',m('today')),('patch',m('point')),('MLB',M)): print(n,'mean in-zone place toward the batter, in: %.2f'%f(A)[0],f(A)[1])
