# 7b2a: a fitted rule (map7.py --once) as the engine's lever.   python3 arm7.py ONCE.json OUT.json [KEY=JSON ..]
import json,sys; import map7; from map7 import knots,G; import numpy as np
X,K=json.load(open(sys.argv[1]))['all']; y0,y1=[np.asarray(v).round(2).tolist() for v in knots(X)]; r=lambda k,n=4:round(X[k],n)
S=dict(per=2.037,foot=2.744,mean=-.023,A=r('A'),bat=r('bat'),inside=r('c'),topped=r('kt'),under=r('ku'),sd=r('s0'),lost=abs(r('kk')),turned=r('uu'),stray=dict(at=r('w'),turned=r('wt'),lost=r('wk'),mid=r('m2',2),sd=round(float(np.exp(X['s2'])),2)),field=G.tolist(),ground=y0,air=y1,left=[r('rl',2),r('ra',2)],turn=dict(at=10.55,W=41.8,la=[-30,-10,-4,0,4,8,12,16,24,40,60],by=[.66,1.95,3.5,5.75,7.9,10.2,14.7,18.6,23.6,21.4,16.4]))
A={'SWING.steer':S}
for a in sys.argv[3:]: k,v=a.split('=',1); A[k]=json.loads(v)
json.dump(A,open(sys.argv[2],'w'),indent=1)
