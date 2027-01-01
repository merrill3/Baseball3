# 4d1 (739) part 2b (chosen after part 2's rows were seen): which step of the plate appearance carries a gap: one family of rates by count swapped at a time, A's for B's, each alone.   python3 -I part2b.py NAME..
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib739 import *
def prep2(d):
    q=d[d.balls.le(3)&d.strikes.le(2)&d.e.notna()].copy(); q['c']=(q.balls*3+q.strikes).astype(int); q['o']=np.select([q.pa&q.ev.eq('hit_by_pitch'),q.sw&q.whiff,q.sw&q.ev.ne(''),q.sw,q.cs,q['take']],[5,2,4,3,1,0],-1); q['in_']=q.e<=0; return q[(q.o>=0)]
def par(q):
    g=q.groupby('c'); r=lambda n,m:(n.groupby('c').size().reindex(range(12),fill_value=0)/m.groupby('c').size().reindex(range(12),fill_value=1)).values; s=q[q.o.isin([2,3,4])]; t=q[q.o<2]; h=q[q.o==5]; z,x=q.in_,~q.in_; nh=q[q.o!=5]
    zi=r(nh[nh.in_],nh); a=nh[nh.in_]; b=nh[~nh.in_]; return dict(hbp=r(h,q),zone=zi,swing=(r(a[a.o>1],a),r(b[b.o>1],b)),call=(r(a[a.o==1],a[a.o<2]),r(b[b.o==1],b[b.o<2])),miss=(r(a[a.o==2],a[a.o>1]),r(b[b.o==2],b[b.o>1])),foul=(r(a[a.o==3],a[a.o>2]),r(b[b.o==3],b[b.o>2])),contact=q[q.o==4].groupby('c').w.mean().reindex(range(12)).fillna(.37).values)
def run(p):
    Z=[p['zone'],1-p['zone']]; R=np.zeros((12,6)); R[:,5]=p['hbp']
    for i in(0,1): w=(1-p['hbp'])*Z[i]; s=p['swing'][i]; c=p['call'][i]; m=p['miss'][i]; f_=p['foul'][i]; R[:,0]+=w*(1-s)*(1-c); R[:,1]+=w*(1-s)*c; R[:,2]+=w*s*m; R[:,3]+=w*s*(1-m)*f_; R[:,4]+=w*s*(1-m)*(1-f_)
    P=np.zeros(12); P[0]=1; k=b=w=h=0.
    for bl in range(4):
        for st in range(3):
            i=bl*3+st; t=P[i]/(1-(R[i,3] if st==2 else 0)); a=t*R[i]
            if bl==3: b+=a[0]
            else: P[i+3]+=a[0]
            if st==2: k+=a[1]+a[2]
            else: P[i+1]+=a[1]+a[2]+a[3]
            w+=a[4]*p['contact'][i]; h+=a[5]
    return np.array([100*k,100*b,1000*(w+.69*b+.72*h)])
for n in sys.argv[1:]:
    q=prep2(load(n)); s=q[q.sp]; print('==',n); 
    for l,A,B in (('first time through less second (starters)',s[s.bf<=9],s[s.bf.between(10,18)]),('home hitters less visiting, starters, batters 1-5',s[(s.h==1)&(s.bf<=5)],s[(s.h==0)&(s.bf<=5)]),('home less visiting, batters 6-18',s[(s.h==1)&s.bf.between(6,18)],s[(s.h==0)&s.bf.between(6,18)]),('home less visiting, innings 1-8',q[(q.h==1)&(q.inning<9)],q[(q.h==0)&(q.inning<9)])):
        a,b=par(A),par(B); x=run(b); print(l,': k bb w whole %+.2f %+.2f %+.1f |'%tuple(run(a)-x),' | '.join('%s %+.2f %+.2f %+.1f'%(f_,*(run({**b,f_:a[f_]})-x)) for f_ in b)); st=lambda Q,z:[100*Q[(Q.strikes==z)&Q.o.isin([2,3,4])].o.eq(2).mean(),100*Q[(Q.strikes==z)&~Q.in_&(Q.e<12)].o.gt(1).mean()]
        print('     by strikes 0 1 2, misses a swing / chases:',' '.join('%+.1f/%+.1f'%tuple(np.array(st(A,z))-st(B,z)) for z in(0,1,2)))
