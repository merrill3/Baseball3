# is "ours loses MORE mean exit speed far out" robust? (1) ours with glanced balls' speed as recorded (evw); (2) MLB's no-speed fouls put in soft (10th percentile of the step's tracked fouls)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from core import *
m,o=get(); AT=(26.5,33.5,39.5); a=mlb(); x=prep(a[~a.fair&a.ev.isna()&a[['dep','bs','mph','ins']].notna().all(axis=1)].copy())
st=lambda v:np.r_[v.mean(),np.percentile(v,[25,50,75,90])]
def se(q,col,s,c1,c2): 
    D=np.array([st(q[col][(q.g==i)&(q.side==s)&(np.abs(q.dep-c1)<1.5)].values)-st(q[col][(q.g==i)&(q.side==s)&(np.abs(q.dep-c2)<1.5)].values) for i in range(4)]); return D.std(0,ddof=1)/2
for s,dx in ((2,6),(1,6),(1,12),(2,-12)):
    c1,c2=AT[s],AT[s]+dx; w=lambda q,c:(q.side==s)&(np.abs(q.dep-c)<1.5)
    print('%-7s %.1f -> %.1f  mean 25th 50th 75th 90th lost'%(SN[s],c1,c2))
    print('   MLB tracked          ',' '.join('%5.1f'%v for v in st(m.ev[w(m,c1)].values)-st(m.ev[w(m,c2)].values)))
    def withx(c): f=m.ev[w(m,c)&~m.fair].values; return np.r_[m.ev[w(m,c)].values,np.full(int(w(x,c).sum()),np.percentile(f,10))]
    print('   MLB + no-speed soft  ',' '.join('%5.1f'%v for v in st(withx(c1))-st(withx(c2))))
    for col,nm in (('ev','ours, losses paid     '),('evw','ours, as recorded     ')): print('   %s'%nm,' '.join('%5.1f (%.1f)'%v for v in zip(st(o[col][w(o,c1)].values)-st(o[col][w(o,c2)].values),se(o,col,s,c1,c2))))
    print('   glanced (route 1) of 100 touched, ours, at ref and there: %.0f %.0f | under 70 mph of 100: MLB %.0f %.0f, ours paid %.0f %.0f, ours recorded %.0f %.0f'%(100*(o.route[w(o,c1)]==1).mean(),100*(o.route[w(o,c2)]==1).mean(),100*(m.ev[w(m,c1)]<70).mean(),100*(m.ev[w(m,c2)]<70).mean(),100*(o.ev[w(o,c1)]<70).mean(),100*(o.ev[w(o,c2)]<70).mean(),100*(o.evw[w(o,c1)]<70).mean(),100*(o.evw[w(o,c2)]<70).mean()))
