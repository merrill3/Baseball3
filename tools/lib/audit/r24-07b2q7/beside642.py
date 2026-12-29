# 7b2q7 part 4: the man on second on an infielder's grounder, MLB beside hbfw and the arms named; every gate of this play.   python3 -I -W ignore beside642.py ARM,ARM SEED .. > out/beside.txt      (after r24-07b2q4/ours639.py for each arm; the first arm is the one judged)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib642 import *; import lib640,json; from multiprocessing import Pool
A=['hbfw']+sys.argv[1].split(','); J=A[1]; S=[int(x) for x in sys.argv[2:]]; D='/root/w/r642'; YM=(2024,2025,2026); GO=[]
O={a:ours(a) for a in A}; O={a:d[d.y.isin(S)] for a,d in O.items()}; M=mlb(); mp=plays(); sh=lambda v,f='%5.1f':' '.join(f%x for x in v)
def gate(n,ok): GO.append((n,bool(ok))); return 'pass' if ok else 'MISS'
def nf(a):
    C='play outs occ i pos px py T0 ev la sp L v vb F F8 seen go choice m1 s0 carry judge dive near end code park est open up ran xfer thr cov run id sdir br nout'.split(); o=[]
    for s in S: q=pd.DataFrame(np.fromfile('%s/%s-%d.nf'%(D,a,s),'f4').reshape(-1,len(C)).astype('f8'),columns=C); q['y']=s; o.append(q)
    q=pd.concat(o,ignore_index=True); q=q[(q.i==1)&(q.la<9.5)&~q.park.isin(PK)]; q['who2']=q.y*1e6+q.id; return q
PK=lib640.parks(); N={a:nf(a) for a in A}
def alone(q): q=q[(q.occ==2)&(q.code!=4)].copy(); q['dir']=q.sp; q['sl']=np.clip(np.digitize(q.dir,E)-1,0,9); q['P']=q.pos.isin((1,2)); q['cell']=np.where(q.P,10+np.clip(q.sl,2,8),q.sl); q['side']=np.where(q.dir>0,'behind','front'); q['go']=q.go*1.; return q
B={a:alone(N[a]) for a in A}; print('arms: '+', '.join('%s (outs on him at third %d)'%(a,((N[a].choice==3)&(N[a].end==0)).sum()) for a in A)); print('judged: '+J)
u=lambda d,st,o:d[(d.st==st)&(d.outs==o)]; print('\nheld / up / out at third, of 100: MLB | '+' | '.join(A))
for st,o in (('2',0),('2',1),('23',0),('23',1)):
    f=lambda d:[pct(u(d,st,o),'r2',v) for v in ('held','up','out')]; m=f(M); L=[f(O[a]) for a in A]; x=L[1]; ok=abs(m[0]-x[0])<=8 and abs(m[1]-x[1])<=8 and (st=='23' or abs(m[2]-x[2])<=1.5); t='held, up, out: on %s, %d out'%(st,o); print('  on %-3s %d out | %s | %s | %s'%(st,o,sh(m),' | '.join(sh(v) for v in L),'read, not gated' if (st,o)==('23',1) else gate(t,ok)))
print('\nGOES BY DIRECTION, second alone (plays)'); k8=n8=0
for s in range(10):
    m=mp[mp.sl==s]; L=[B[a][B[a].sl==s] for a in A]; c=len(m)>=100 and len(L[1])>=100; w=abs(100*m.go.mean()-100*L[1].go.mean())<=10; n8+=c; k8+=c and w; print('  %-12s %5.1f (%4d) | %s | %s'%(N10[s],100*m.go.mean(),len(m),' | '.join('%5.1f (%4d)'%(100*q.go.mean(),len(q)) for q in L),('within 10' if w else 'OUT') if c else 'under 100'))
print('  within 10: %d of %d: %s'%(k8,n8,gate('direction, eight of ten',k8>=8))); k5=0; print('GOES BY WHO; the infielder\'s own outs, of 100 who go')
for n,ps in WHO:
    m=mp[mp.pos.isin(ps)]; L=[B[a][B[a].pos.isin(ps)] for a in A]; w=abs(100*m.go.mean()-100*L[1].go.mean())<=10; k5+=w; out=lambda q:100*((q.choice==3)&(q.end==0)).sum()/q.go.sum(); print('  %-17s %5.1f %5.1f | %s | %s'%(n,100*m.go.mean(),100*m.own.sum()/m.go.sum(),' | '.join('%5.1f %5.1f'%(100*q.go.mean(),out(q)) for q in L),'within 10' if w else 'OUT'))
print('  within 10: %d of 5: %s'%(k5,gate('who, four of five',k5>=4)))
print('  short in the hole (past -15), nearer: own outs of 100 who go: MLB %s | %s'%(sh([100*x.own.sum()/x.go.sum() for x in (mp[(mp.pos==6)&(mp.dir<-15)],mp[(mp.pos==6)&(mp.dir>=-15)])]),' | '.join(sh([100*((x.choice==3)&(x.end==0)).sum()/x.go.sum() for x in (B[a][(B[a].pos==6)&(B[a].dir<-15)],B[a][(B[a].pos==6)&(B[a].dir>=-15)])]) for a in A)))
def seas(c,k): v=np.array(c,float)*k; return v.mean(),max(v.std(ddof=1),v.mean()**.5)/len(v)**.5
K=30/28; print('\nA LEAGUE-SEASON (error)'); mo=(55.5,4.3); fcm=(7.2,1.8)   # out/fielder.txt
own=lambda q:[int(((q.y==s)&(q.choice==3)&(q.end==0)).sum()) for s in S]; print('  outs by the infielder\'s own play: MLB %.1f (%.1f)'%mo)
for a in A: c=own(N[a]); v,e=seas(c,K); z=(v-mo[0])/np.hypot(e,mo[1]); print('    %-9s %5.1f (%.1f) seasons %s | %+.1f errors%s'%(a,v,e,' '.join('%.0f'%(x*K) for x in c),z,' | '+gate('the infielder\'s own outs',abs(z)<=2) if a==J else ''))
F=lambda q:q[(q.occ==2)&(q.choice==3)&(q.nout==0)&(q.end!=0)]; print('  a choice, nobody out, second alone: MLB %.1f (%.1f), of them with an error 3.8, none 3.4'%fcm)
for a in A:
    f=F(N[a]); g=f[f.m1>0]; c=[int((g.y==s).sum()) for s in S]; v,e=seas(c,K); z=(v-fcm[0])/np.hypot(e,fcm[1]); ne=len(S); print('    %-9s %5.1f (%.1f) seasons %s | %+.1f errors%s | wild %.1f, not %.1f | scored a hit (the batter safe anyway) %.1f'%(a,v,e,' '.join('%.0f'%(x*K) for x in c),z,' | '+gate('the failed throw',abs(z)<=2) if a==J else '',(g.code==4).sum()*K/ne,(g.code!=4).sum()*K/ne,(f.m1<=0).sum()*K/ne))
print('\nFAST THIRD LESS SLOW THIRD (cut over the plays), goes of 100 as counted; on one mix of balls (error) | the spread between runners beyond chance, by pairs, sd of 100: every ball; in front; variance (error)')
mp['x']=mp.go-habit(mp); r={}
def fs(q):
    q=q[q.v.notna()]; a,b=np.quantile(q.v,[1/3,2/3]); o=[]
    for w in (q,q[q.side=='front']): f,s=w[w.v>b],w[w.v<=a]; o+=[100*(f.go.mean()-s.go.mean()),100*(f.x.mean()-s.x.mean()),100*(f.x.var()/len(f)+s.x.var()/len(s))**.5]
    v=pairsd(q,q.x,B=500); w=q[q.side=='front']; return o,sd(v[0]),sd(pairs(w,w.x)[0]),v[0],v[1],q.v.std()
for a,q in [('MLB',mp)]+[(a,B[a]) for a in A]: q['x']=q.go-habit(q); o=r[a]=fs(q); print('  %-9s every ball %+5.1f; %+5.1f (%.1f) | in front %+5.1f; %+5.1f (%.1f) || %5.1f; %5.1f; %.5f (%.5f) | sd of speed %.2f'%((a,)+tuple(o[0])+o[1:]))
print('  fast less slow, on one mix, in front, within 6: %s | the spread within a third: %s'%(gate('fast less slow',abs(r['MLB'][0][4]-r[J][0][4])<=6),gate('the spread between runners',abs(r[J][1]/r['MLB'][1]-1)<=1/3)))
def wp(j):
    a,s=j; n=c=0
    for l in open('%s/%s-%d.ev'%(D,a,s)):
        d=json.loads(l)
        if d['k']=='g': n+=2; c+=sum(e['e'] in ('wp','pb') for e in d['log'])
    return c/n
if __name__=='__main__':
    with Pool(4) as p: W=p.map(wp,[(a,s) for a in A for s in S],1)
    for i,a in enumerate(A): v=W[i*len(S):(i+1)*len(S)]; print('  wild pitches and passed balls a team-game (.343): %-9s %.3f (%.3f)'%(a,np.mean(v),np.std(v,ddof=1)/len(v)**.5))
    x=lambda d,st,f:((d.outs<2)&d.st.isin(st)&f(d)).sum()
    for n,f in (('all safe, no error',lambda d:d.d=='none'),('the batter only',lambda d:d.d=='first')): print('  %-20s a man on second not forced: MLB %.0f | %s'%(n,x(M,['2','23'],f)/3*30/29,' | '.join('%.0f'%(x(O[a],['2','23'],f)/len(S)*K) for a in A)))
    print('\nGATES OF THIS PLAY, %s: %d of %d%s'%(J,sum(b for _,b in GO),len(GO),''.join('\n  MISS: '+n for n,b in GO if not b)))
