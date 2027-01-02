import sys,os,pickle,collections
W=sys.argv[1]; A=sys.argv[2]; sys.path.insert(0,A+'/r24-07b2y3d2'); sys.path.insert(0,A+'/r24-07b2y3d')
import io,contextlib
import rows747 as Rw
P=Rw.plays(); P.to_pickle(W+'/sessP.pkl')
mine=pickle.load(open(W+'/myplays.pkl','rb')); K5=Rw.K5; ON=Rw.ON
s=collections.defaultdict(collections.Counter); m=collections.defaultdict(collections.Counter)
for k,occ,o2,e in zip(P.k,P.occ,P.o2,P.e): s[k,occ,o2][tuple(e)]+=1
for k,y,occ,o2,e,*_ in mine:
    if k in K5: m[k,occ,o2][e]+=1
print('kind totals session/mine:',{k:(sum(sum(v.values()) for q,v in s.items() if q[0]==k),sum(sum(v.values()) for q,v in m.items() if q[0]==k)) for k in K5})
print('by year session',P.groupby('y').size().to_dict(),'mine',dict(collections.Counter(y for k,y,*_ in mine if k in K5)))
tn=td=0
for k in K5:
    top=sorted([q for q in s if q[0]==k],key=lambda q:-sum(s[q].values()))[:5]
    for q in top:
        a,b=s[q],m[q]; keys=set(a)|set(b); l1=sum(abs(a[e]-b[e]) for e in keys); tn+=sum(a.values()); td+=l1
        big=max(keys,key=lambda e:abs(a[e]-b[e])); print('%-8s on %-3s %s  n session %4d mine %4d  endings %d/%d  sum|diff| %2d  largest single diff %+d (ending %s: %d vs %d)'%(k,ON[q[1]],'2out' if q[2] else '<2  ',sum(a.values()),sum(b.values()),len(a),len(b),l1,b[big]-a[big],''.join(map(str,big)),a[big],b[big]))
print('25 states: plays %d, sum of |count diffs| %d'%(tn,td))
# all states
print('all 80 states: session plays %d, mine %d, sum|diff| %d'%(sum(sum(v.values()) for v in s.values()),sum(sum(v.values()) for v in m.values()),sum(abs(s[q][e]-m[q][e]) for q in set(s)|set(m) for e in set(s[q])|set(m[q]))))
