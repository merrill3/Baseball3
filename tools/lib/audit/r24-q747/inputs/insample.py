# (1) is my chain the session's? (2) the session's floor reproduced; (3) the plan's cell test for each form, fitted on all three years; (4) the two wholes that miss
import sys,os,math,collections
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import overfit as O
A=sys.argv[2]; sys.path.insert(0,A+'/r24-07b2y3d2'); sys.path.insert(0,A+'/r24-07b2y3d')
P=O.load(sys.argv[1]); t=O.Fit(P)
import rows747 as Rw, pandas as pd
PP=pd.read_pickle(sys.argv[1]); T=Rw.Tab(PP); mx=0; mx2=0
for k in O.K5:
    for occ in range(8):
        a=t.chain(k,occ,0); b,_=T.chain(k,occ); mx=max(mx,max(abs(a.get(e,0)-b.get(e,0)) for e in set(a)|set(b)))
        for o2 in (0,1):
            a=t.own(k,occ,o2,30); b=T.row(k,occ,o2)[0]; mx2=max(mx2,max(abs(a.get(e,0)-b.get(e,0)) for e in set(a)|set(b)))
print('my chain against the session\'s, 40 kind-by-men-on words, largest difference in any ending\'s share: %.2e; my own>=30/pooled/chain against the session\'s rows, 80 states: %.2e'%(mx,mx2))
# the session's floor: .98 p + .02 / (cells squared)
d=[]
for y in (2024,2025,2026):
    f=O.Fit([p for p in P if p[1]!=y])
    for k,yy,occ,o2,e in [p for p in P if p[1]==y]:
        g=(sum(5-max(1,j) for j in range(4) if j==0 or occ>>(j-1)&1))**2; a=f.own(k,occ,o2,30).get(e,0); b=f.chain(k,occ,o2).get(e,0); d.append(math.log(.98*a+.02/g)-math.log(.98*b+.02/g))
d=np.array(d); print('the session\'s own floor, tables less chain: %+.4f (%.4f)  [the report: -.0096 (.0050)]'%(d.mean(),d.std(ddof=1)/len(d)**.5))
# the cell test
def cells(D,occ): return {(j,tt):sum(p for e,p in D.items() if e[j]==tt) for j in range(4) if j==0 or occ>>(j-1)&1 for tt in range(max(1,j),5)}
F=collections.OrderedDict()
F['session (own30, outs pooled, chain)']=lambda k,occ,o2:t.own(k,occ,o2,30)
F['chain everywhere']=lambda k,occ,o2:t.chain(k,occ,o2)
F['chain, ladder group']=lambda k,occ,o2:t.chain(k,occ,o2,'group')
F['chain, ladder outs']=lambda k,occ,o2:t.chain(k,occ,o2,'outs')
F['own30, pooled, chain group']=lambda k,occ,o2:t.own(k,occ,o2,30,lad='group')
for m in (10,30,100): F['own + %d chain'%m]=(lambda m:lambda k,occ,o2:t.mix(k,occ,o2,m))(m)
F['own + 30 chain group']=lambda k,occ,o2:t.mix(k,occ,o2,30,'group')
F['own + 30 chain outs']=lambda k,occ,o2:t.mix(k,occ,o2,30,'outs')
N=collections.Counter((k,occ,o2) for k,y,occ,o2,e in P); got=collections.defaultdict(collections.Counter)
for k,y,occ,o2,e in P:
    for j in range(4):
        if j==0 or occ>>(j-1)&1: got[k,occ,o2][j,e[j]]+=1
print('\nTHE PLAN\'S CELL TEST, fitted on all three years (states with 30 plays, and each kind whole):')
for nm,f in F.items():
    Acc={}
    for (k,occ,o2),n in N.items():
        c=cells(f(k,occ,o2),occ)
        for key in ((k,occ,o2),(k,occ,'any'),(k,'WHOLE')):
            a=Acc.setdefault(key,{'n':0,'c':collections.defaultdict(lambda:[0,0,0.])}); a['n']+=n
            for cc,v in c.items(): x=a['c'][cc]; x[0]+=n; x[1]+=got[k,occ,o2].get(cc,0); x[2]+=n*v
    tot=p1=p2=0; worst=0; wh={}; w1=0
    for key,a in Acc.items():
        if a['n']<30: continue
        for cc,(m,cnt,x) in a['c'].items():
            p=cnt/m; q=p if 0<cnt<m else (cnt+1)/(m+2); z=(x/m-p)/math.sqrt(q*(1-q)/m); tot+=1; p1+=abs(z)>1+1e-6; p2+=abs(z)>2; worst=max(worst,abs(z))
            if key[1]=='WHOLE':
                w1+=abs(z)>1+1e-6
                if key[0] in('dropOut','dropIn') and cc==(2,4): wh[key[0]]='%.0f for %.0f (%+.1f, n %d)'%(100*x/m,100*p,z,m)
    print('  %-36s cells %d, past one error %3d, past two %2d, worst %.2f; whole-kind cells past one %d; man on second home after an outfield drop %s, infield %s'%(nm,tot,p1,p2,worst,w1,wh['dropOut'],wh['dropIn']))
# first and second: the man on second home
print('\nmen on first and second (third or not), the man on second home, on MLB\'s own states:')
for nm,f in F.items():
    n=a=b=0
    for k,y,occ,o2,e in P:
        if occ&3==3: n+=1; a+=e[2]==4; b+=sum(p for ee,p in f(k,occ,o2).items() if ee[2]==4)
    print('  %-36s n %d MLB %.1f form %.1f'%(nm,n,100*a/n,100*b/n))
