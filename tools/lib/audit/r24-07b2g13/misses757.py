# 757: read, never gated: misses of 100 swings a mph by kind and depth, and the same by year.   python3 -I -B -W ignore misses757.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib757 import *
def table(q,ys):
    q=q[(q.d.abs()<=6)&q.dep.notna()]; c=(q.kind*36+((q.dep-12)//6).clip(-1,6)*0+(q.st>=2)*18+np.digitize(q.z,CUT[0])*3+np.digitize(q.ins,CUT[1])).values.astype(int)
    for k in range(3):
        for lo,hi in ((-99,99),(-99,18),(18,24),(24,30),(30,36),(36,42),(42,99)):
            i=((q.kind==k)&(q.dep>=lo)&(q.dep<hi)).values; f=lambda j:(lambda p:p[0]/p[1])(fe(q.d.values[j],100.*(q.res.values[j]==0),c[j],np.ones(j.sum()))); print('  %-10s depth %s: %+.2f |'%(KN[k],'all' if hi-lo>150 else '%d to %d'%(lo,hi),f(i)),' '.join('%+.2f'%f(i&(q.y.values==y)) for y in ys),'| miss of 100 %.1f'%(100*(q.res.values[i]==0).mean()))
CUT=pd.read_pickle(W+'/hold757.pkl')[0]
if __name__=='__main__': table(own(theirs()),YS)
