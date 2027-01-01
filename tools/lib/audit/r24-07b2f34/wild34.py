# 7b2f34 (703): the code's wild feeds to second beside the flat failures, of 100 gone (wild ones are outside "went"); first only and every state with first.   python3 -I -W ignore wild34.py t9 t10
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib34 import *
m6=mlb26()
for a in sys.argv[1:]:
    o=ours34(m6,a)
    for st,D in (('first only',F1(o)),('every state',DP1(o))):
        for n,k in (('pitcher',D.end==1),('the four',D.end.between(3,6)),('catcher',D.end==2)):
            z=D[k]; g=z.went.sum(); print('%s %-11s %-8s gone %d: wild feed (error, all up a base) %.2f of 100 (%d), flat failure %.2f (%d), race lost %.2f (%d)'%(a,st,n,g,100*z.wild.sum()/g,z.wild.sum(),100*z.flat.sum()/g,z.flat.sum(),100*z.lostrace.sum()/g,z.lostrace.sum()))
