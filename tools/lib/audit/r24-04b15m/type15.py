# Direction, hard fouls and exit speed by pitch type, MLB and ours.   SCR=.. python3 type15.py ARM-SEED[,..]
from lib15 import *; from ours15 import ours
O=ours(sys.argv[1].split(','),True); O['fo']=(O.pull.abs()>45)*1; M=parts(mlb([2024,2025,2026],False)); M=M[M.la.notna()&M.ev.notna()&((M.foul==1)|(M.inplay==1))]; M['fo']=(M.foul==1)*1
print('type | mean pull of fair balls | spread | balls 90+ mph at -10 to 35 degrees fouled % | their depth | depth of fair | exit speed fair ; MLB then ours')
for t in 'FF SI FC SL ST CU CH FS'.split():
    o=[]
    for D in (M,O): D=D[D.t==t]; f=D[D.fo==0]; h=D[(D.ev>=90)&D.la.between(-10,35)]; o.append((f.pull.mean(),f.pull.std(),100*h.fo.mean(),h.depth.mean(),f.depth.mean(),f.ev.mean(),100*(f.ev>=95).mean(), h[h.fo==1].ev.mean()-h[h.fo==0].ev.mean()))
    print(t,' | '.join('%6.1f %6.1f'%z for z in zip(*o)))
