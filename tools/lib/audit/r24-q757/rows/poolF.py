import sys,numpy as np; sys.path.insert(0,__file__.rsplit('/',1)[0]); from lib import *
m=load()
for nm,season in (('by season',True),('pooled',False)):
    S=Rows(m,season); F=S.rowsF(np.ones(S.ng)); J=((S.gy==2026)|(S.go==1)).astype(float); FJ=S.rowsF(J); print(nm,'| F balls',len(S.a['gm']),'| SD of d in cells: all %.3f, judged %.3f | mph an inch all %.4f, judged %.4f'%(F[0],FJ[0],F[2],FJ[2]))
