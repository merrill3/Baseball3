# 7b2f47 (716): the paper: each man's share from t14's rows. Two pins: his own glove (mine), all of count (a) (the brief's). Writes arms/t15.json (glove) and arms/t15a.json.   python3 -I -W ignore fit47.py
import os,sys,json; H=os.path.dirname(os.path.abspath(sys.argv[0])); sys.path.insert(0,H); from lib47 import *
M,O=load(['t14']); o=O['t14']; L={}
for p in PS:
    n=(o.qm==p).values; d=rate(((o.el==1).values&n),n,o.y.values); th=rate(cntO(o,p,'throw'),n,o.y.values)[0]; g,a=(rate(cntM(M,p,c),(M.end==p).values,M.y.values) for c in ('glove','a')); L[p]=(min(1,g[0]/d[0]),min(1,max(0,(a[0]-th)/d[0])))
    print('%-8s share drawn on %.2f of 100 | MLB glove %.2f, (a) %.2f; ours throws %.2f | share: glove %.3f (%.3f), all of (a) %.3f | paper (a): glove pin %.2f, (a) pin %.2f'%(NP[p],d[0],g[0],a[0],th,L[p][0],L[p][0]*np.hypot(g[1]/g[0],d[1]/d[0]),L[p][1],L[p][0]*d[0]+th,L[p][1]*d[0]+th))
for i,nme in ((0,'t15'),(1,'t15a')):
    A=json.load(open(W+'arms/t14.json')); m=A['BALL.misplay']; m['four']['err']={k:round(float(L[p][i]),3) for k,p in (('1B',3),('2B',4),('3B',5),('SS',6))}; m['P']['err']=round(float(L[1][i]),3)
    for f in (H+'/arms/%s.json'%nme,W+'arms/%s.json'%nme): json.dump(A,open(f,'w'))
    print(nme,m['four']['err'],m['P']['err'])
