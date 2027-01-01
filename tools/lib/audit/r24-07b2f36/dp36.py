# 7b2f36 (705): double plays with first only, balls caught in the air left in on both sides (the count of the brief's 54.0 and 51.1).   python3 -I -W ignore dp36.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib36 import *
AR=['t10','t10n','t11']; proof(AR); M=F1(mlb36()); m6=mlb26(); O={a:F1(ours36(m6,a)) for a in AR}
for p in (6,4): print(nm[p],' | '.join('%s %.1f (%s) %.1f'%(n,t[0],f0(t[2]),t[1]) for n,t in [(n,pc(d[d.end==p],lambda z:z.turn)) for n,d in [('MLB',M)]+list(O.items())]))
