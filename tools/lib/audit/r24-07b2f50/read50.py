# 7b2f50 (722): THE VERDICT, by 720b's rule. Proof first; every row to out/rows50.txt; to the screen: rows past two and past four by group, the six groups' numbers with the spreads, the outcome. Written and pushed before seeds 687 to 690 were played.
# SEEDS="687 688 689 690" KD=. KF=. python3 -W ignore read50.py J0 J0n J1 J1n [tag]
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib50 import *; from itertools import combinations
a0,a0n,a1,a1n=sys.argv[1:5]; tag=sys.argv[5] if len(sys.argv)>5 else 'rows50'; GS='ABCDEF'; K=dict(A=3,B=2,C=3,D=int(os.environ['KD']),E=2,F=int(os.environ['KF'])); FLOOR=dict(A=9.1,B=23.3,C=5.0,D=5.3,E=2.5,F=2.6)
proof(sys.argv[1:5]); M=T50('MLB'); A={a:T50(a) for a in sys.argv[1:5]}; J=judged(M); g=M['g']; assert J.sum()==71; z={a:off(t,M) for a,t in A.items()}; z0,z1=z[a0],z[a1]
st=lambda v:'%+.1f%s'%(v,'****' if abs(v)>4 else '**' if abs(v)>3 else '*' if abs(v)>2 else ''); yy=lambda v:' '.join('%.1f'%x for x in v); T0,T1=A[a0],A[a1]
with open(H5+'/out/%s.txt'%tag,'w') as f:
    print('group, row (r: read, not judged) | MLB (years) error, out of | today (seasons) error, errors off | the arm (seasons) error, errors off; * past two, ** three, **** four',file=f)
    for i,n in enumerate(M['n']):
        print('%s%s %-38s | %.2f (%s) %.2f n %d | %.2f (%s) %.2f %s | %.2f (%s) %.2f %s'%(g[i],' ' if J[i] else 'r',n,M['lv'][i],yy(M['yv'][i]),M['er'][i],M['N'][i],T0['lv'][i],yy(T0['yv'][i]),T0['er'][i],st(z0[i]),T1['lv'][i],yy(T1['yv'][i]),T1['er'][i],st(z1[i])),file=f)
        if abs(z1[i])>2 or not J[i]: print('%s%s %-36s MLB %.2f | today %.2f %s | arm %.2f %s'%(g[i],' ' if J[i] else 'r',n,M['lv'][i],T0['lv'][i],st(z0[i]),T1['lv'][i],st(z1[i])))
def num(yv,sm): a=yv.mean(1); e=np.maximum(sm,yv.std(1,ddof=1)/np.sqrt(yv.shape[1])); q=(a-M['lv'])/np.hypot(e,M['er']); return np.array([(q[(g==G)&J]**2).mean() for G in GS])
def spread(a,b):
    y=np.c_[A[a]['yv'],A[b]['yv']]; sm=(A[a]['sm']+A[b]['sm'])/2; d=[num(y[:,list(c)],sm)-num(y[:,[i for i in range(8) if i not in c]],sm) for c in combinations(range(8),4) if 0 in c]; assert len(d)==35; return np.sqrt((np.array(d)**2).mean(0))
S0,S1=spread(a0,a0n),spread(a1,a1n); V={a:[(v[(g==G)&J]**2).mean() for G in GS] for a,v in z.items()}; okp=True; near=[]
print('group (judged) | today past 2, past 4 | arm past 2 (k), past 4 | number: today (null), arm (null) | spreads today, arm, 717; used | today less arm, in spreads')
for i,G in enumerate(GS):
    q=(g==G)&J; c,x=(abs(z1[q])>2).sum(),(abs(z1[q])>4).sum(); okp&=c<=K[G] and x==0; s=max(S0[i],S1[i],FLOOR[G]); d=V[a0][i]-V[a1][i]; near.append(d>2*s)
    print('%s (%d) | %d, %d | %d (%d), %d %s | %.1f (%.1f), %.1f (%.1f) | %.1f, %.1f, %.1f; %.1f | %+.1f, %.1f %s'%(G,q.sum(),(abs(z0[q])>2).sum(),(abs(z0[q])>4).sum(),c,K[G],x,'passes' if c<=K[G] and x==0 else 'MISSES',V[a0][i],V[a0n][i],V[a1][i],V[a1n][i],S0[i],S1[i],FLOOR[G],s,d,d/s,'nearer' if d>2*s else 'NOT BY TWO SPREADS'))
print('OUTCOME:','(i) PASS' if okp else '(ii) MISS, NEARER IN ALL SIX' if all(near) else '(iii) MISS, and not nearer by two spreads in '+' '.join(G for G,n in zip(GS,near) if not n))
w=(abs(z1)>abs(z0)); print('rows further off than today (judged and read): '+'; '.join('%s%s %s %s for %s'%(g[i],'' if J[i] else 'r',M['n'][i],st(z1[i]),st(z0[i])) for i in np.where(w)[0]))
