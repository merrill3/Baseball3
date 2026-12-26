# 4b10a q4.py's means, to import
from base10a import *
def means(D,by):
    g=D.groupby(by+['c'],observed=True).agg(n=('a','size'),a=('a','mean'),z=('z','mean')).reset_index(); b=g[g.c==0].rename(columns={'n':'n0','a':'a0','z':'z0'}).drop(columns='c'); g=g.merge(b,on=by); g['w']=g.n*g.n0/(g.n+g.n0); g=g[(g.n>=3)&(g.n0>=8)]; g['da']=(g.a-g.a0)*g.w; g['dz']=(g.z-g.z0)*g.w; return g
