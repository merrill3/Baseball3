# 7b2p (552): 551's runner rows, ours only (MLB's column is 551's), the first arm the base: took the base (error); outs of 100 tries; the change from the base and its error from seed to seed; steals.   python3 -W ignore runners52.py "SEEDS" ARM ..
import sys,os,json,numpy as np; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2r'); from multiprocessing import Pool; from both import ours,KN
D='/root/w/r8'; S=[int(s) for s in sys.argv[1].split()]; A=sys.argv[2:]; M=dict(s13=(33.2,2.0),s2h=(68.3,3.1),d1h=(39.8,7.1),f3h=(80.4,2.3),f2t=(30.2,3.7))
def one(a): d=ours(a,S,D); return {k:(100*x.took.mean(),50/len(x)**.5,100*x.out.sum()/x.tried.sum(),[100*x[x.seed==s].took.mean() for s in S]) for k,x in d.groupby('kind')}
if __name__=='__main__':
    with Pool(4) as P: R=dict(zip(A,P.map(one,A)))
    for k in KN: print('%-28s MLB %.1f out %.1f'%(KN[k],*M[k]),*['| %s %.1f (%.1f) out %.1f'%(a,*R[a][k][:3])+('' if a==A[0] else ' %+.2f (%.2f)'%(lambda q:(q.mean(),q.std(ddof=1)/len(S)**.5))(np.array(R[a][k][3])-R[A[0]][k][3])) for a in A])
    b=None
    for a in A:
        J=[json.load(open('%s/%s-%d.steal'%(D,a,s))) for s in S]; t=np.array([sum(j['tries'][1:3])/4860 for j in J]); f=np.array([100*sum(j['safe'][1:3])/sum(j['tries'][1:3]) for j in J]); b=b or (t,f)
        ch=' '.join('off %s: goes %.2f of 1,000 asks;'%(n,1e3*sum(j['go'][i] for j in J)/sum(j['ask'][i] for j in J)) for i,n in ((1,'first'),(2,'second')))
        print('steals %-6s tries %.3f a team-game, safe %.1f | change %+.3f (%.3f), %+.2f (%.2f) | the odds of a try, summed: %s'%(a,t.mean(),f.mean(),(t-b[0]).mean(),(t-b[0]).std(ddof=1)/len(S)**.5,(f-b[1]).mean(),(f-b[1]).std(ddof=1)/len(S)**.5,ch))
