# 7b2f35 (704), AFTER part 1's rows were seen: what becomes of soft grounders by the batter's third (all runners), the gap's size in errors, second's share of plays made, within the batter's side, and our race as seen.   python3 -I -W ignore after35.py
import os,sys,io,contextlib; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0])))
with contextlib.redirect_stdout(io.StringIO()): from read35 import *
proof(AR)
for c in ('bt','bspd'):
    a,b=wide(M,c,0,75),wide(P,c,0,75); a2,b2=slope(M,grp(M,c),0,75),slope(P,grp(P,c),0,75); print(c,'ours less MLB: middle half',sh((b2[0]-a2[0],np.hypot(a2[1],b2[1]))),'every runner',sh((b[0]-a[0],np.hypot(a[1],b[1]))),'| MLB every runner by year',' '.join(sh(wide(M,c,0,75,[y])) for y in Y))
print('of 100 under 75, every runner, slow middle fast: second | first out | hit | error, other')
for n,d in (('MLB',M),('ours',P)):
    g=grp(d,'bt',False); R=[]
    for j in (0,1,2): e=d[(d.ev<75).values&(g==j)]; w=e.went; R.append([100*w.mean(),100*(~w&e.out1).mean(),100*(~w&~e.out1&e.hit).mean(),100*(~w&~e.out1&~e.hit).mean()])
    print(' ',n,' | '.join(' '.join('%.1f'%r[i] for r in R) for i in range(4)))
def made(d): return d[d.went|d.out1]
for n,d in (('MLB',made(M)),('ours',made(P))): print('  second, of plays made at second or first, fast less slow:',n,sh(slope(d,grp(d,'bt',False),0,75)))
for L_,t in ((0,'right'),(1,'left')): print('  within',t+'-handed, by sprint, every runner: MLB',sh(slope(M[M.L==L_],grp(M[M.L==L_],'bspd',False),0,75)),'ours',sh(slope(P[P.L==L_],grp(P[P.L==L_],'bspd',False),0,75)))
e=P[(P.y>=651)&(P.ev<75)&P.bt.notna()]; g=grp(e,'bt',False); m_=(e.seen-(.0936+.0318*e.td2/10)).values; print('t9, by slow middle fast: seconds seen less the bar',' | '.join(pct(m_[g==j]) for j in (0,1,2)),'| had at',' '.join('%.2f'%e.T0_.values[g==j].mean() for j in (0,1,2)))
