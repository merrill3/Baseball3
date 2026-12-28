# 7b2q2: where each part acts (hbf's plays, its choice against the old rule's on the same seconds), and the thin rows on both arms over both sets.   python3 -W ignore acts.py > out/acts.txt
import sys; sys.path[:0]=['../r24-07b2q']; from lib623 import *; from lib623 import C as CC
g=4*2430*2; o=pd.concat([pd.DataFrame(np.fromfile('/root/w/r628/hbf-%d.gb'%s,'f4').reshape(-1,42).astype('f8'),columns=CC) for s in (619,620,621,622)])
f3=o.occ.isin([3,7]); f4=o.occ==7; old=np.where((o.m4>.12),4,np.where((o.m3>.12),3,np.where(o.m2>.12,2,1))); w=old!=o.choice; D='P C 1B 2B 3B SS'.split()
print('plays read %d (%.2f a team-game); choice changed %d (%.3f a team-game)'%(len(o),len(o)/g,w.sum(),w.sum()/g))
for n,i in (('third refused (he cannot step on it)',(old==3)&w),('home refused',(old==4)&w),('second refused, first baseman',(old==2)&w&(o.pos==3)),('second refused, pitcher',(old==2)&w&(o.pos==1)),('anything else',w&(old==1)|w&(old==2)&~o.pos.isin([1,3]))): print('  %-38s %5d, %.3f a team-game; goes to: %s; by %s'%(n,i.sum(),i.sum()/g,o[i].choice.value_counts().to_dict(),{D[int(k)-1]:v for k,v in o[i].pos.value_counts().items()}))
h=o[f4&(o.choice==4)]; print('home, full: throws %d, with .12 s or less %d; nobody out %.1f of 100 full plays'%(len(h),(h.m4<=.12).sum(),100*((o.nout==0)&(o.choice==4)&f4).sum()/f4.sum()))
sys.path[:0]=['../r24-07b2r','../r24-07b2r5']; import both
from gates import R,t
A={('hb15',0):('hb15','/root/w/r623',[603,604,605,606]),('pick',0):('hbq','/root/w/r623',[603,604,605,606]),('hb15',1):('hb15','/root/w/r628',[619,620,621,622]),('pick',1):('hbf','/root/w/r628',[619,620,621,622])}
X={k:(both.ours(a,S,D),S) for k,(a,D,S) in A.items()}; print('thin rows: MLB, within | hb15, with the choice: 603-606 | 619-622 | all eight, choice less hb15 (error)')
for n,k,f,m,wi,out in R:
    if n not in ('B1 right','A5 center','A4 third, none out','A5 right','B2 on the ground'): continue
    v={q:np.array([t(d[d.seed==s],k,f,out)[0] for s in S]) for q,(d,S) in X.items()}; z=np.r_[v['pick',0]-v['hb15',0],v['pick',1]-v['hb15',1]]; al=np.concatenate([*v.values()]); e=al.std(ddof=1)
    print('  %-20s %.1f %d | %.1f %.1f | %.1f %.1f | %+.1f (%.1f) | both arms, sixteen seasons %.1f (%.1f), room at six seasons %.1f errors'%(n,m,wi,*[v[q].mean() for q in (('hb15',0),('pick',0),('hb15',1),('pick',1))],z.mean(),z.std(ddof=1)/8**.5,al.mean(),e/4,(wi-abs(al.mean()-m))/(e/6**.5)))
