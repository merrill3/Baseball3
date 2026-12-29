# 7b2u4 part 3: the told range of every judged row, from the build rounds alone: the centre is the mean of rounds 4 to 6 (a fitted row: halfway between that and MLB, since the last solve moves it there), the width two errors of a four-season mean by the build seasons' own scatter.   python3 -I told662.py DIR ROUND ..  -> told662.json
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from judge662 import *
D=sys.argv[1]; X=[json.load(open('%s/r%s.rows.json'%(D,r))) for r in sys.argv[2:]]; M=target(); t={}
for k in NOT+FITTED:
    v=np.array([x[k][2] for x in X]); sd=((v-v.mean(1,keepdims=True)).std()*(v.shape[1]/(v.shape[1]-1))**.5); c=np.mean([x[k][0] for x in X]); c=(c+M[k][0])/2 if k in FITTED else c; lo,hi=c-sd,c+sd; t[k]=[round(max(lo,0) if c>=0 else lo,2),round(hi,2)]; print('  %-28s MLB %6.2f | %.2f to %.2f%s'%(k,M[k][0],*t[k],'' if k in FITTED or abs(c-M[k][0])<=2*np.hypot(sd/2,M[k][1]) else ' | told: a miss'))
json.dump(t,open(H+'/told662.json','w'),indent=0)
