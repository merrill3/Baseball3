# 7b2f37 (706): 705's four gone rows, as played, t11 + t11n + t12 pooled (the architect's third line); written after read37's rows were seen.   python3 -I -W ignore gone37.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib37 import *
<<<<<<< HEAD
AR=['t11','t11n','t12']; proof(AR); M=FD(mlb36()); m6=mlb26(); o=pd.concat([FD(ours37(m6,a)).assign(j=i) for i,a in enumerate(AR)],ignore_index=True); y=(o.y+1000*o.j).values
=======
AR=['t11','t11n',os.environ.get('NEW','t12')]; proof(AR); M=FD(mlb36()); m6=mlb26(); o=pd.concat([FD(ours37(m6,a)).assign(j=i) for i,a in enumerate(AR)],ignore_index=True); y=(o.y+1000*o.j).values
>>>>>>> fd861c23be1a6306c9ca3f5fdd52b8cd40aa3f98
for p,t,a,b in ROW: m=pc(M[ck(M,p,a,b)],W1); k=ck(o,p,a,b); v=val(o.went.values[k]*1.,y[k]); print('%s %s MLB %.1f (%.1f), ours %.1f (%.1f): %+.1f, %.1f errors'%(nm[p],t,m[0],m[1],v[0],v[1],v[0]-m[0],(v[0]-m[0])/np.hypot(m[1],v[1])))
