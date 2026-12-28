# 7b2f2: the level, with the ramp's height held (30 to 120 degrees, .45 s): `least` that makes our batters try for second as often as Savant's estimate says (raw; mended, which is MLB's own total) on the same balls; by band. Played with the game's draws.   python3 -W ignore level.py
from lib48 import *
D=side('sixd','b2',lambda d:d); D=D[np.isfinite(clock(D,'b2'))]; m=clock(D,'b2',(30,120,0,.45)); a=D.p.abs()
print('least, seconds (error): to the raw estimate | to the mended one | plays')
for n,s in (('all',a<99),('low',D.low==1),('14 up',D.low==0),('low, inside 32',(D.low==1)&(a<32)),('low, gaps',(D.low==1)&a.between(10,24)),('low, lines',(D.low==1)&(a>=38)),('low, left line',(D.low==1)&(D.p<=-38)),('low, right line',(D.low==1)&(D.p>=38)),('14 up, gaps',(D.low==0)&a.between(10,24)),('14 up, lines',(D.low==0)&(a>=38))):
    q=D[s]; r=[late(q,'b2',m[s.values],q[c].values) for c in ('pp','exp')]; print('  %-18s %+.2f (%.2f) | %+.2f (%.2f) | %d'%(n,r[0][0],r[0][1],r[1][0],r[1][1],r[0][4]))
