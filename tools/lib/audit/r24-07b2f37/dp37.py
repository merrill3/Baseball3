# 7b2f37 (706): double plays with first only, balls caught in the air left in on both sides (705's count of the brief's 54.0 and 43.1).   python3 -I -W ignore dp37.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib37 import *
<<<<<<< HEAD
AR=['t11','t11n','t12']; proof(AR); M=F1(mlb36()); m6=mlb26(); O={a:F1(ours37(m6,a)) for a in AR}
=======
AR=['t11','t11n',os.environ.get('NEW','t12')]; proof(AR); M=F1(mlb36()); m6=mlb26(); O={a:F1(ours37(m6,a)) for a in AR}
>>>>>>> fd861c23be1a6306c9ca3f5fdd52b8cd40aa3f98
for p in (6,4,3,5): print(nm[p],' | '.join('%s %.1f (%s) %.1f'%(n,t[0],f0(t[2]),t[1]) for n,t in [(n,pc(d[d.end==p],lambda z:z.turn)) for n,d in [('MLB',M)]+list(O.items())]))
