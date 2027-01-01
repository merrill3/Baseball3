# 7b2f47 (716): written AFTER part 0's rows were seen: whose throws are wild, with nobody on (one place to throw) and over every kind.   python3 -I -W ignore after47.py t14
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib47 import *
M,O=load(sys.argv[1:]); E=lambda d:(d.bases==0).values
for p in PS: show('own throw, nobody on '+NP[p],*row(M,O,p,'throw',sm=E)); show('own glove, nobody on '+NP[p],*row(M,O,p,'glove',sm=E))
for p in PS: m=rate(((M.ch==p)&(M.cls==1)).values,(M.end==p).values,M.y.values); print('own throw, any kind, %s MLB %.2f (%.2f)'%(NP[p],m[0],m[1]))
