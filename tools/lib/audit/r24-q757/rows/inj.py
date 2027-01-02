# INPUT against JUDGED with the drift's share counted as the games split it (from the architect's replayed arrays in /root/w); and how much of JUDGED shares hitters and seasons with INPUT (my reader)
import sys,numpy as np; sys.path.insert(0,__file__.rsplit('/',1)[0]); from lib import *
W='/root/w'; P=np.load(W+'/p757.npy')[0]; SN=['all','2024','2025','2026','even','odd','input','judged']; p={k:P[i] for i,k in enumerate(SN)}
B={k:np.load(W+'/b757-%s.npy'%k) for k in ('judged','2024','2025','2026','input')}; s={k:v.std(0,ddof=1) for k,v in B.items()}; Y=np.stack([p[k] for k in ('2024','2025','2026')]); sy=np.stack([s[k] for k in ('2024','2025','2026')]); sd=Y.std(0,ddof=1); tau=np.sqrt(np.maximum(0,sd**2-(sy**2).mean(0)))
G=np.array(list('A'*36+'B'*18+'C'*17+'D'*36+'E'*13+'F'*9)); d=p['input']-p['judged']
for nm,c in (('as the packet has it (.625 of the drift)',.625),('as the games split the years (.375)',.375),('sampling alone',0.)):
    z=d/np.sqrt(s['input']**2+s['judged']**2+c*tau**2); print(nm,': rows past two',*('%s %d'%(g,(np.abs(z)>2)[G==g].sum()) for g in 'ABCDEF'),'| all',int((np.abs(z)>2).sum()),'| largest %.1f'%np.abs(z).max())
print('rows where the drift (years beyond sampling) is above zero:',*('%s %d'%(g,(tau>0)[G==g].sum()) for g in 'ABCDEF'))
m=load(); S=Rows(m); t=S.t; inp=(t['y']<2026)&(S.go[t['gm']]==0); jud=~inp; hs_in=np.unique(t['hu'][inp]); u_in=np.unique(t['unit'][inp])
print('JUDGED touched balls: %d; from the same hitter and season as some INPUT ball: %.1f of 100; from a hitter (any season) seen in INPUT: %.1f of 100; from the seasons INPUT is drawn from (2024, 2025): %.1f of 100'%(jud.sum(),100*np.isin(t['hu'][jud],hs_in).mean(),100*np.isin(t['unit'][jud],u_in).mean(),100*(t['y'][jud]<2026).mean()))
print('games: input %d, judged %d, in both %d'%(len(np.unique(t['gm'][inp])),len(np.unique(t['gm'][jud])),len(np.intersect1d(t['gm'][inp],t['gm'][jud]))))
