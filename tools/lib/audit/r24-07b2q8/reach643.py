# 7b2q8 part 1: the clock at short, at MLB's own value, put into second2's logged plays by weights (and into second2s's), nothing else moved; each row of 642's gates.   python3 -I -W ignore reach643.py > out/reach.txt      Writes /root/w/clock643.json (short's line for an arm).
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib643 import *
CLOCK=-1.15
def line(q,N,c,m):
    """the line by direction for the plays m, moved so that his share at each knot stays the old rule's, with c a second in it"""
    x=q[m&(q.occ==2)&(q.open==1)]; H=hat(x.sdir.values,N['KI']); z0=base(x,N); t=pmean(z0,N['own']); d=np.full(len(N['KI']),-c*x.F.mean()); I=1e-3*np.eye(len(d)); a=d.copy()
    for _ in range(60):
        z=z0+c*x.F.values+H@d; p=pmean(z,N['own']); h=(pmean(z+.01,N['own'])-p)/.01; g=H.T@(t-p)-1e-3*(d-a); s=np.clip(np.linalg.solve(H.T@(H*h[:,None])+I,g),-1,1); d+=s
        if abs(s).max()<1e-9: break
    return d
def newp(q,N,c,which):
    """his chance with c a second at the fielders in `which`, each fielder's own line re-centred"""
    z=base(q,N); 
    for m in which: k=(m&~q.P).values; d=line(q,N,c,m&~q.P); z=np.where(k,z+c*q.F.values+hat(q.sdir.values,N['KI'])@d,z)
    return pgo(q,N,z)
MLB={'own outs':(55.5,4.3),'the failed throw':(7.2,1.8)}
def mrows():   # MLB beside, as beside642.py has it
    M=mlb(); mp=plays(); R={}
    for st in ('2','23'):
        for o in (0,1): x=M[(M.st==st)&(M.outs==o)]; R.update({'%s, %d out: %s'%(st,o,v):pct(x,'r2',v) for v in ('held','up','out')})
    for s in range(10): R['goes: '+N10[s]]=100*mp[mp.sl==s].go.mean()
    for n,ps in WHO: R['goes: '+n]=100*mp[mp.pos.isin(ps)].go.mean()
    return {**R,'short, hole: own outs of 100 who go':18.2,'short, nearer: own outs of 100 who go':4.2,'fast less slow, in front':6.9,'between runners':8.7,'own outs':55.5,'the failed throw':7.2}
def lim(k):   # how far from MLB 642's gate lets a row be; None: read
    if k.startswith('23, 1'): return None
    if k.startswith(('2, ','23, 0')): return (None if k.startswith('23') else 1.5) if k.endswith('out: out') else 8
    if k.startswith('goes'): return 10
    return {'fast less slow, in front':6,'between runners':2.9}.get(k)
def smooth(q,N,p): # expected counts, no draw of ours in them but the plays
    th=p*pth(q,N)*(q.open==1)*((q.choice!=4)); n=q.y.nunique(); s=lambda x:np.array([x[(q.y==y).values].sum()*K for y in sorted(q.y.unique())]); a=s(th*tag(q.F)); f=s(th*(1-tag(q.F))*((q.occ==2)&(q.m1>0))); return a,f
if __name__=='__main__':
    m=mrows(); ones=lambda q:np.ones(len(q))
    for a in ('second2','second2s'):
        q=load(a); N=arm(a); p=pgo(q,N); p1=newp(q,N,CLOCK,[q.short]); w=wgo(q,p,p1); T,B=bys(q,w),bys(q,ones(q)); r,b=rows(q,w),rows(q,ones(q)); e,e0=se(T),se(B); dd=se(T-B); x=q[q.short&(q.occ==2)]
        print('=== %s with the clock at short (%+.2f a second), plays %d, at short alone %d; weights %.2f to %.2f, mean %.4f | seconds at short: mean %+.2f sd %.2f | short\'s line, log-odds: was %s, moved by %s'%(a,CLOCK,len(q),len(x),w.min(),w.max(),w.mean(),x.F.mean(),x.F.std(),N['I'],line(q,N,CLOCK,q.short).round(2)))
        print('  %-38s MLB   | %s | with the clock (error) | moved by (error)'%('',a)); lost=[]
        for k in r:
            l=lim(k); s=''
            if k in MLB: z,z0=((v-MLB[k][0])/np.hypot(s_,MLB[k][1]) for v,s_ in ((r[k],e[k]),(b[k],e0[k]))); s='%+.1f errors (it was %+.1f): %s'%(z,z0,'inside two' if abs(z)<=2 else 'OUTSIDE TWO')
            elif l is not None and k in m: ok,ok0=(abs(v[k]-m[k])<=l for v in (r,b)); s='within %g'%l if ok else 'OUT of %g'%l; lost+=[k]*int(ok0 and not ok); s+='' if ok0 else ' (out before)'
            print('  %-38s %5s | %5.1f (%.1f) | %5.1f (%.1f) | %+.1f (%.1f) | %s'%(k,'%.1f'%m[k] if k in m else '-',b[k],e0[k],r[k],e[k],r[k]-b[k],dd[k],s))
        print('  by season, own outs: %s | failed: %s'%(' '.join('%.0f'%v for v in T.loc['own outs']),' '.join('%.0f'%v for v in T.loc['the failed throw'])))
        for n,pp in (('as built',p),('with the clock',p1)): o,f=smooth(q,N,pp); print('  the expected counts, %-14s own outs %.1f (%.1f), the failed throw %.1f (%.1f)'%(n,o.mean(),o.std(ddof=1)/len(o)**.5,f.mean(),f.std(ddof=1)/len(f)**.5))
        print('  gated rows lost: %s'%(lost or 'none')); ok=all(abs((r[k]-MLB[k][0])/np.hypot(e[k],MLB[k][1]))<=2 for k in MLB) and not lost; print('  %s: %s\n'%(a,'IT REACHES' if ok else 'IT DOES NOT REACH'))
        # what it turns on: where the throws that fail are, by the seconds
        g=(q.choice==3)&(q.occ==2)&(q.nout==0)&(q.end!=0)&(q.m1>0); print('  the failed throws by who had it (as logged, a season): %s; at short by the seconds the ball beats him by:'%{n:round(float(g[q.pos.isin(ps)].sum()*K/8),1) for n,ps in WHO}); c=pd.cut(q.F,[-9,-1,-.5,-.25,0,.25,.5,1,9]); s=q.short&(q.occ==2)
        for k,i in q[s].groupby(c[s],observed=False).groups.items(): j=q.index.isin(i); print('     %-14s plays %4d, goes %5.1f, with the clock %5.1f | failed a season %.1f, with the clock %.1f | own outs %.1f, %.1f'%(k,j.sum(),100*p[j].mean(),100*p1[j].mean(),g[j].sum()*K/8,w[j&g].sum()*K/8,(j&(q.choice==3)&(q.end==0)).sum()*K/8,w[j&(q.choice==3)&(q.end==0)].sum()*K/8))
        print()
