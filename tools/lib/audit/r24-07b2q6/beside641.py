# 7b2q6 part 4: the man on second on an infielder's grounder, MLB beside hbfw and `second`.   python3 -I -W ignore beside641.py [SEEDS] > out/beside.txt      (after r24-07b2q4/ours639.py for each arm)
import sys,os; H0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H0+'/../r24-07b2q4'); from lib639 import *; import json; from multiprocessing import Pool
S=[int(x) for x in sys.argv[1:]] or [635,636,637,638]; A=('hbfw','second'); M=mlb(); O={a:ours(a) for a in A}; O={a:d[d.y.isin(S)] for a,d in O.items()}; u=lambda d,st,o:d[(d.st==st)&(d.outs==o)]; miss={a:0 for a in A}; ne=lambda d:d[d.d!='error']
print('held / up / out at third / inning over, of 100: MLB | '+' | '.join(A)+'   (gate: held, up and out each within 8)')
for st in ('2','23'):
    for o in (0,1):
        f=lambda d:[pct(u(d,st,o),'r2',v) for v in ('held','up','out','over')]; m=f(M); L=[f(O[a]) for a in A]
        for a,x in zip(A,L): miss[a]+=max(abs(p-q) for p,q in zip(m[:3],x))<=8
        print('  on %-3s %d out | %s | %s | %s'%(st,o,' '.join('%5.1f'%v for v in m),' | '.join(' '.join('%5.1f'%v for v in x) for x in L),'second: '+('pass' if max(abs(p-q) for p,q in zip(m[:3],L[1]))<=8 else 'MISS')))
print('cells within 8, of 4:',{a:int(v) for a,v in miss.items()})
P=[('pitcher, catcher',(1,2)),('first',(3,)),('second',(4,)),('third',(5,)),('short',(6,))]; g=lambda d:ne(d[(d.outs<2)&(d.st=='2')]); go=lambda d:d.r2.isin(['up','out'])
def thrown(x,m): return (x.r2=='out')|((x.events=='fielders_choice') if m else (x.throw1==3))
print('\nSECOND ALONE, by who had it: goes of 100; of those thrown at; out'); ok=0
for n,ps in P+[('all',(1,2,3,4,5,6)),]:
    f=lambda d,m:(lambda x:(100*go(x).mean(),100*thrown(x[go(x)],m).mean(),pct(x[go(x)],'r2','out')))(g(d)[g(d).pos.isin(ps)]); v=[f(M,1)]+[f(O[a],0) for a in A]; w=abs(v[0][0]-v[2][0])<=10; ok+=w and n!='all'; print('  %-17s '%n+' | '.join('%5.1f %5.1f %5.1f'%x for x in v)+('' if n=='all' else ' | goes within 10: %s'%('yes' if w else 'NO')))
print('  goes within 10, of 5: %d (gate 4)   by side of the ball, behind, in front: '%ok+' | '.join('%.1f %.1f'%tuple(100*go(q[q.side==k]).mean() for k in ('behind','front')) for q in [g(M)]+[g(O[a]) for a in A]))
print('\nA LEAGUE-SEASON, under two out'); cM=pd.read_pickle('/root/w/m641.pkl'); own=(cM.k==3).sum()/3*30/29; yr=[(cM[cM.y==y].k==3).sum()*30/29 for y in (2024,2025,2026)]
o3=lambda d:((d.outs<2)&(d.r2=='out')); mm=[o3(M[M.y==y]).sum()*30/29 for y in (2024,2025,2026)]; print('  outs at third: MLB %.0f (years %s), of them the infielder\'s own %.0f (%s)'%(np.mean(mm),' '.join('%.0f'%x for x in mm),own,' '.join('%.0f'%x for x in yr)))
for a in A: v=[o3(O[a][O[a].y==s]).sum()*30/28 for s in S]; e=max(np.std(v,ddof=1),np.mean(v)**.5)/len(v)**.5; em=(np.mean(mm)/3)**.5; eo=(own/3)**.5; print('    %-6s %.0f (%.1f), seasons %s | from 78: %+.1f errors | from the infielder\'s own: %+.1f errors'%(a,np.mean(v),e,' '.join('%.0f'%x for x in v),(np.mean(v)-np.mean(mm))/np.hypot(e,em),(np.mean(v)-own)/np.hypot(e,eo)))
for n,f in (('all safe, no error',lambda x:x.d=='none'),('the batter only',lambda x:x.d=='first')): print('  %-20s with a man on second not forced: '%n+' | '.join('%.0f'%v for v in [((M.outs<2)&M.st.isin(['2','23'])&f(M)).sum()/3*30/29]+[((O[a].outs<2)&O[a].st.isin(['2','23'])&f(O[a])).sum()/len(S)*30/28 for a in A]))
for n,f in (('on 13',lambda d:(d.st=='13')),('on 3',lambda d:d.st=='3')): print('  the man on third not touched, %s, held up out: '%n+' | '.join(' '.join('%.1f'%pct(x,'r3',v) for v in ('held','up','out')) for x in [ne(O[a][(O[a].outs<2)&f(O[a])]) for a in A]))
def wp(j):
    a,s=j; n=c=0
    for l in open('/root/w/r641/%s-%d.ev'%(a,s)):
        d=json.loads(l)
        if d['k']=='g': n+=2; c+=sum(e['e'] in ('wp','pb') for e in d['log'])
    return c/n
with Pool(4) as p: W=p.map(wp,[(a,s) for a in A for s in S],1)
for i,a in enumerate(A): v=W[i*len(S):(i+1)*len(S)]; print('  wild pitches and passed balls a team-game (.343): %s %.3f (%.3f)'%(a,np.mean(v),np.std(v,ddof=1)/len(v)**.5))
