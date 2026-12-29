# 7b2x part 3: ours, the same counts (rec644.js, hbfw, 631 to 634), beside MLB's.   python3 -I -W ignore part3.py > out/part3.txt   (after part2.py)
import json,numpy as np,pandas as pd,os
from concurrent.futures import ProcessPoolExecutor as Pool
S=(631,632,633,634); OF={'LF','CF','RF'}
def one(s):
    P=[];R=[];g=0
    for l in open('/root/w/r644/hbfw-%d.ev'%s):
        d=json.loads(l)
        if d.get('k')=='g': g+=1; continue
        P.append((s,d['o'],sum(1<<i for i in range(3) if d['on'][i]),tuple(d['going']),tuple(d['stole']),d['c'],d['foul'],d['n'][0],d['n'][1]))
        if not d['c'] or d['o']>=2: continue
        for r in d['r']:
            R.append(dict(r,s=s,o=d['o'],on1=d['on'][0],on2=d['on'][1],on3=d['on'][2],balls=d['n'][0],strikes=d['n'][1],who=d['fd'],la=d['la'],ev=d['ev'],tc=d['tc'],x=d['at'][0],y=d['at'][1],stole=int(r['b'] in d['stole']),code=d['code'],m=d['m'],h=d['h'],end=d['rn'][r['b']-1]))
    return P,R,g
def load():
    with Pool(4) as p: q=list(p.map(one,S))
    print('games',[x[2] for x in q])
    P=pd.DataFrame([i for x in q for i in x[0]],columns='s o occ going stole c foul balls strikes'.split()); R=pd.DataFrame([i for x in q for i in x[1]]); R['out']=R.out.fillna(0).astype(int); R['of']=R.who.isin(OF); R['z']=np.where(R.la<10,'<10',np.where(R.la<25,'10-25',np.where(R.la<=50,'25-50','>50'))); return P,R
def rate(q,k='out'):
    d=q[k].sum(); n=len(q); g=q.groupby('s')[k].agg(['sum','size']).reindex(S).fillna(0); r=(g['sum']/g['size'].clip(lower=1)).values; p=d/max(n,1); e=max(np.sqrt(max(p*(1-p),1/max(n,1)**2)/max(n,1)),np.std(r,ddof=1)/2 if n>=80 else 0); return d,n,1000*p,1000*e,d/4
if __name__=='__main__':
    P,R=load(); R.to_pickle('/root/w/o644.pkl'); M=pd.read_pickle('/root/w/d644.pkl'); M['who']=M.who
    print('ends agree with the outs noted',int(((R.end==0)!=(R.out==1)).sum()),'rows that differ')
    f=P[(P.foul==0)|(P.c==1)]; one1=f[(f.occ&1)==1]
    print('\n== the rules that set him going, balls in play and caught fouls, four seasons'); 
    for b in (1,2,3):
        q=f[(f.occ&(1<<(b-1)))>0]; st=q.stole.map(lambda t:b in t); go=q.going.map(lambda t:b in t); u=q.o<2
        print('off %d: balls %d; under two out %d, stealing %d (%.1f of 100), full-count rule %d; two out %d, stealing %d, full-count rule %d'%(b,len(q),u.sum(),(st&u).sum(),100*(st&u).sum()/u.sum(),(go&~st&u).sum(),(~u).sum(),(st&~u).sum(),(go&~st&~u).sum()))
        qc=q[(q.c==1)&u]; print('    caught, under two out: %d, stealing %d (%.1f of 100); full count, one out: %d, stealing %d'%(len(qc),qc.stole.map(lambda t:b in t).sum(),100*qc.stole.map(lambda t:b in t).mean(),((qc.balls==3)&(qc.strikes==2)&(qc.o==1)).sum(),qc[(qc.balls==3)&(qc.strikes==2)&(qc.o==1)].stole.map(lambda t:b in t).sum()))
    mr=lambda q,b:(int(q['d%d'%b].sum()),len(q),1000*q['d%d'%b].mean() if len(q) else 0,q['d%d'%b].sum()/3)
    print('\n== doubled off, by angle and who caught it: MLB (3 seasons) | ours (4) | ours going | ours not going')
    tot=np.zeros(3)
    for b in (1,2,3):
        for w,o in (('INF',False),('OF',True)):
            for z in ('<10','10-25','25-50','>50'):
                m=mr(M[M['on%d'%b]&(M.of==o)&(M.z==z)],b); q=R[(R.b==b)&(R.of==o)&(R.z==z)]; r=rate(q); go=q[q.going==1]; no=q[q.going==0]
                print('off %d %-3s %-6s MLB %4d of %6d %6.1f, a season %5.1f (chances %5.0f) | ours %4d of %6d %6.1f (%.1f), a season %5.1f (chances %5.0f) | going %d of %d | not %d of %d'%(b,w,z,*m,m[1]/3,*r[:4],r[4],r[1]/4,go.out.sum(),len(go),no.out.sum(),len(no))); tot+=[m[3],r[4],go.out.sum()/4]
    print('a season: MLB %.0f, ours %.0f, of ours going %.0f'%tuple(tot))
    print('by season',R.groupby('s').out.sum().to_dict())
    I=R[(~R.of)&(R.la<25)]; MI=M[(~M.of)&(M.launch_angle<25)]
    print('\n== infielders\' catches under 25 degrees, not going: by who caught it')
    for b in (1,2,3):
        for w in ('P','1B','2B','SS','3B'):
            m=mr(MI[MI['on%d'%b]&(MI.who==w)],b); q=I[(I.b==b)&(I.who==w)&(I.going==0)]; qq=q[q.la>=10]; m2=mr(MI[MI['on%d'%b]&(MI.who==w)&(MI.launch_angle>=10)],b)
            print('off %d %-2s MLB %3d of %4d %5.0f | ours %3d of %4d %5.0f || 10 to 25 degrees: MLB %3d of %3d %5.0f | ours %3d of %3d %5.0f'%(b,w,*m[:3],*rate(q)[:3],*m2[:3],*rate(qq)[:3]))
    print('\n== what ours has: off first, second empty or taken, 10 to 25 degrees, not going')
    for lab,c1,c2 in (('second empty',MI[~MI.on2],I[I.on2==0]),('second taken',MI[MI.on2],I[I.on2==1])): m=mr(c1[c1.on1&(c1.launch_angle>=10)],1); q=c2[(c2.b==1)&(c2.going==0)&(c2.la>=10)]; print(lab,'MLB %d of %d %.0f, | ours %d of %d %.0f'%(*m[:3],*rate(q)[:3]))
    print('\n== where the ball is caught: feet from his bag (MLB Savant\'s mark; ours the catch), infielders under 25 degrees; and seconds in the air. 10 50 90 of 100, chances a season')
    for b in (1,2,3):
        m=MI[MI['on%d'%b]]; q=I[I.b==b]; Q=lambda x:' '.join('%5.2f'%v for v in np.nanquantile(x,[.1,.5,.9])); print('off',b,'MLB feet',Q(m['bag%d'%b]),'s',Q(m.air),'n %.0f'%(len(m)/3),'| ours feet',Q(np.hypot(q.x-{1:63.64,2:0,3:-63.64}[b],q.y-{1:63.64,2:127.28,3:63.64}[b])),'s',Q(q.tc),'n %.0f'%(len(q)/4))
        for w in ('P','1B','2B','SS','3B'): print('     by',w,'chances a season MLB %.0f ours %.0f; feet from the bag, median MLB %.0f ours %.0f; seconds MLB %.2f ours %.2f'%(len(m[m.who==w])/3,len(q[q.who==w])/4,m[m.who==w]['bag%d'%b].median(),q[q.who==w].fd.median(),m[m.who==w].air.median(),q[q.who==w].tc.median()))
    print('\n== going (stealing), by what was caught: out of; seconds to spare = his time back less the ball\'s with the tag (above 0: the ball first)')
    G=R[R.going==1].copy(); G['late']=G.tBack-(G.tBall+.12); G['k']=G.z+np.where(G.of,' OF',' INF')
    for b in (1,2):
        for k,x in G[G.b==b].groupby('k'): print('off %d %-9s out %3d of %3d (%.0f of 100); in the air %.1f s; feet off his base when caught %3.0f; ball beats him by %s; raced %d'%(b,k,x.out.sum(),len(x),100*x.out.mean(),x.tc.median(),x.sAt.median(),' '.join('%.2f'%v for v in np.nanquantile(x.late,[.1,.5,.9])),x.tBall.notna().sum()))
    print('\n== the freeze (10 to 25 degrees, infielder): each part, seconds, 10 50 90 of 100')
    F=R[R.froze==1].copy(); F['late']=F.tBack-(F.tBall+.12); Q=lambda x:' '.join('%.2f'%v for v in np.nanquantile(x,[.1,.5,.9]))
    for b in (1,2,3):
        x=F[F.b==b]; print('off %d n %d out %d | caught at %s | turns at %s (before the catch %.0f of 100) | off the bag %s ft | way back takes %s | back at %s | ball there %s (himself %.0f of 100) | ball beats him by %s'%(b,len(x),x.out.sum(),Q(x.tc),Q(x.tOff),100*(x.tOff<x.tc-.001).mean(),Q(x.sAt),Q(x.back0),Q(x.tBack),Q(x.tBall),100*x.self.mean(),Q(x.late)))
        for w in ('P','1B','2B','SS','3B'):
            y=x[x.who==w]
            if len(y)>9: print('      %-2s out %d of %d; caught %s, turns %s, back %s, ball %s, ball beats him by %s; feet of the catch from the bag %s'%(w,y.out.sum(),len(y),Q(y.tc),Q(y.tOff),Q(y.tBack),Q(y.tBall),Q(y.late),Q(y.fd)))
