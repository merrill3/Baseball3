# 7b2h7: the SIZE read (power.py's three numbers), not the candidate. As fences.py: homers at the same ball by direction and year with the candidate, the change of our fences that makes each 7.5 degrees level on 2024 and 2026, flown again to check; and where half the balls go out, ours and MLB's.   python3 -W ignore fences.py
from lib7 import *; from cand import CAND; from parts import curve,use,half
d=pd.read_pickle(TMP+'/pair.pkl'); d=d[d.la0>=14].reset_index(drop=True); tot={2024:123045,2025:123657,2026:123022}; f=d.f.clip(-45,45).values; X=np.arange(-45,46,7.5); mid=(X[1:]+X[:-1])/2; sl=np.clip(((f+45)//7.5).astype(int),0,11)
def by(o,y): m=d.y.isin(y).values; N=sum(tot[i] for i in y)/100; return np.array([(o.hrs-d.hr*1.)[m&(sl==i)].sum()/N for i in range(12)])
def show(n,o):
    print('\n'+n+': homers of 100 fair, ours less MLB\'s, left line to right line'); [print('  %-12s'%str(y),'%+.2f |'%by(o,y).sum(),T(by(o,y),'%+.3f')) for y in ((2024,),(2026,),(2025,),(2024,2026))]; C=curve(o.r.values,f,o.hr1.values); m=d.y.isin((2024,2026)).values; M=curve(d.dist.values[m],f[m],d.hr.values[m]*1.); print('  half go out at: ours',T(half(C),'%4.0f'),'\n                  MLB',T(half(M),'%4.0f'),'\n         ours less it',T(np.subtract(half(C),half(M)),'%+4.0f')); return C
w=draws(d,41); R={}
for n,l in (('today',{'BALL.powD':.125,'BALL.powL':.125}),('candidate',CAND)):
    o=fly(w,'fe',levers=l,seed=41); C=show(n,o); m=d.y.isin((2024,2026)).values; want=np.array([d.hr[m&(sl==i)].sum()+.0 for i in range(12)]); g=np.arange(-20,20.1,.5); q=[]
    base=np.array([o.hrs[m&(sl==i)].sum() for i in range(12)]); own=lambda i,s:(lambda k:use(C,np.clip(o.r.values[k]-s,0,469),f[k]).sum())(m&(sl==i))
    for i in range(12): h=np.array([own(i,s) for s in g]); h=h-np.interp(0,g,h)+base[i]; q.append(np.interp(want[i],h[::-1],g[::-1]))
    sm=np.convolve(np.r_[q[0],q,q[-1]],[.25,.5,.25],'valid'); R[n]=[[-45,round(sm[0],1)]]+[[float(a),round(b,1)] for a,b in zip(mid,sm)]+[[45,round(sm[-1],1)]]; print('  feet to add to our fences, each slice',T(q,'%+5.1f'),'| smoothed',T(sm,'%+5.1f'),'| mean %+.1f'%np.mean(sm))
    os.environ['FENCE']=json.dumps(R[n]); show(n+' with those fences, flown again',fly(w,'fe',levers=l,seed=42)); del os.environ['FENCE']
json.dump(R,open(O7+'fences.json','w'))
