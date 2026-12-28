# 7b2r5n: runners already going with the pitch: ours are marked, MLB's aren't (only two out with a full count can be told, `full`).   python3 -W ignore going.py > out/going.txt
import sys; sys.argv=['x']
from first import *
d=both.ours('hb10',[104,105,106,107],'/root/w/r88'); d=d[d.kind=='s13']; M=both.mlb(); M=M[M.kind=='s13']; k=pd.read_pickle('/root/w9/k.pkl'); k=k[k.kind=='s13'][['ab','full']]; M=M.merge(k,on='ab',how='left')
T=lambda x:'%5d tries %.1f outs %.1f'%(len(x),100*x.tried.mean(),100*x.out.sum()/max(1,x.tried.sum()))
for n,f in (('air u2',lambda x:(x.outs<2)&(x.la>=10)),('ground u2',lambda x:(x.outs<2)&(x.la<10)),('two out',lambda x:x.outs==2)):
    a=d[f(d)]; m=M[f(M)]; g=a[a.steal!=0]; print('%-10s MLB %s%s | ours all %s | standing %s | going %s (%.1f of 100) start kinds %s'%(n,T(m),'' if n!='two out' else ' (full count: %s; else %s)'%(T(m[m.full==1]),T(m[m.full==0])),T(a),T(a[a.steal==0]),T(g),100*len(g)/len(a),g.sk.value_counts().to_dict()))
