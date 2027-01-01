# 7b2f36 (705): is a second round owed? t10's, t10n's and t11's balls replayed at t11's number, the four pinned rows; then each arm's alone, against t11 as played.   python3 -I -W ignore pool36.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib36 import *
AR=['t10','t10n','t11']; proof(AR); x=json.load(open(W+'arms/t11.json'))['BALL.two.near']['flip']; M=FD(mlb36()); m6=mlb26(); O={a:FD(ours36(m6,a)) for a in AR}; G={a:near(o,'a',x)[0] for a,o in O.items()}
y=np.concatenate([O[a].y.values+1000*j for j,a in enumerate(AR)])
for p,t,a,b in ROW:
    m=pc(M[ck(M,p,a,b)],W1); k=np.concatenate([ck(O[q],p,a,b) for q in AR]); v=val(np.concatenate([G[q] for q in AR])[k],y[k]); e=np.hypot(m[1],v[1]); print('%-6s %-8s MLB %.1f (%.1f) | pooled %.1f (%.1f) n %d: %+.1f, %.1f errors |'%(nm[p],t,m[0],m[1],v[0],v[1],k.sum(),v[0]-m[0],(v[0]-m[0])/e),' '.join('%s %.1f'%(q,100*G[q][ck(O[q],p,a,b)].mean()) for q in AR),'| t11 played %.1f'%pc(O['t11'][ck(O['t11'],p,a,b)],W1)[0])
