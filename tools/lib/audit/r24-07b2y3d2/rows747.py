# 7b2y3d2 (747): MLB's joint tables for ERR.bases by plan.md's form, THE TEST of the brief's part 1 beside 744's rows, and the two-years-read-on-the-third check. Counts only.
#   python3 -I -W ignore rows747.py > out/rows747.txt     (needs /root/w/m729.pkl; writes /root/w/bases747.json)
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2y3d')
import shares744 as Z; from shares744 import *
H=os.path.dirname(os.path.abspath(__file__)); K5=['fumble','wild','catch','dropOut','dropIn']; MIN=30; ON=['-','1','2','12','3','13','23','123']; log=[]
def plays():
    M=Z.kinds(mlb()); M=M[M.K.isin(K5)]; R=[]
    for k,y,occ,o,bt,*r in zip(M.K,M.y,M.occ.astype(int),M.o.astype(int),M.bt,M.r1,M.r2,M.r3): R.append((k,int(y),occ,int(o==2),(int(bt),)+tuple(int(r[i]) if occ>>i&1 else 0 for i in range(3))))
    return pd.DataFrame(R,columns='k y occ o2 e'.split())
def fine(occ,e): # the order of the bases holds
    b=e[0]
    for i in range(3):
        if occ>>i&1:
            if e[i+1]<max(i+1,min(4,b+1)): return False
            b=e[i+1]
    return 1<=e[0]<=4
def behind(occ,e,f): # the nearest player behind the runner on f: from where (0 the batter), ended where; and is the runner forced
    s=next((b for b in range(f-1,0,-1) if occ>>(b-1)&1),0); return s,e[s],(occ&((1<<(f-1))-1))==(1<<(f-1))-1
def share(c): n=sum(c.values()); return {k:v/n for k,v in c.items()}
def count(v): d={}; [d.__setitem__(x,d.get(x,0)+1) for x in v]; return d
class Tab:
    def __init__(s,P,note=False):
        s.P=P; s.note=note; s.B={}; s.R={}; s.J={}
        for k,occ,o2,e in zip(P.k,P.occ,P.o2,P.e):
            for q in ((k,occ,o2),(k,occ)): s.J.setdefault(q,[]).append(e)
            for q in ((k,occ&1),(k,),()): s.B.setdefault(q,[]).append(e[0])
            for f in (1,2,3):
                if occ>>(f-1)&1:
                    b,w,fo=behind(occ,e,f)
                    for q in ((k,f,b,fo,w),(k,f,'x',fo,w),('all',f,b,fo,w),('all',f,'x',fo,w)): s.R.setdefault(q,[]).append(e[f])
    def chain(s,k,occ):
        q=next(q for q in ((k,occ&1),(k,),()) if len(s.B.get(q,[]))>=MIN); D={(b,0,0,0):p for b,p in share(count(s.B[q])).items()}; used=['batter %s (%d)'%('by first' if len(q)==2 else 'the kind' if q else 'all',len(s.B[q]))]
        for f in (1,2,3):
            if not occ>>(f-1)&1: continue
            N={}
            for e,p in D.items():
                b,w,fo=behind(occ,e,f)
                if max(f,w+1)>=4: c={4:1.}
                else:
                    Q=[(k,f,b,fo,w),(k,f,'x',fo,w),('all',f,b,fo,w),('all',f,'x',fo,w)]; i=next((i for i,q in enumerate(Q) if len(s.R.get(q,[]))>=MIN),3); v=s.R[Q[i]]; c=share(count(v)); used.append('%d|%d at %d: step %s, n %d%s'%(f,b,w,'abcd'[i],len(v),' THIN, weight %.3f'%p if len(v)<MIN else ''))
                for t,x in c.items(): g=list(e); g[f]=t; g=tuple(g); N[g]=N.get(g,0)+p*x
            D=N
        return D,used
    def row(s,k,occ,o2,chain=False):
        if not chain:
            for i,q in enumerate(((k,occ,o2),(k,occ))):
                if len(s.J.get(q,[]))>=MIN: return share(count(s.J[q])),'12'[i],[]
        D,u=s.chain(k,occ); return D,'3',u
def old(W,k,occ,o2): # 744's row, exact, as the reviewer's check1.py
    w=W[k]; D={}; st=[(p,(b+1,0,0,0),b+1,True) for b,p in enumerate(w['bat']) if p]
    for i in range(3):
        if not occ>>i&1: st=[(p,e,b,False) for p,e,b,f in st]; continue
        nx=[]
        for p,e,b,fo in st:
            ww=w['run'][i][1 if e[0]>1 else 0]; r=ww[(2 if fo else 0)+o2] if isinstance(ww[0],list) else ww
            for t,x in enumerate(r):
                if x: to=min(4,max(i+1+t,b+1 if b<4 else 4)); g=list(e); g[i+1]=to; nx.append((p*x,tuple(g),to,fo))
        st=nx
    for p,e,_,_ in st: D[e]=D.get(e,0)+p
    return D
def cells(D,occ): return {(j,t):sum(p for e,p in D.items() if e[j]==t) for j in range(4) if j==0 or occ>>(j-1)&1 for t in range(max(1,j),5)}
def judge(A,verbose=True): # A: {name: {cell: [n, mlb count, new, old]}}
    tot=[0,0,0]; big={}
    for nm,a in A.items():
        n=a['n']; mis=[[],[]]; w=[0,0]
        for c,(m,cnt,x,y) in a['c'].items():
            p=cnt/m; q=p if 0<cnt<m else (cnt+1)/(m+2); se=(q*(1-q)/m)**.5; tot[0]+=1
            for i,v in enumerate((x,y)):
                z=(v/m-p)/se; w[i]=z if abs(z)>abs(w[i]) else w[i]
                if abs(z)>1+1e-6: tot[i+1]+=1; mis[i].append('%s>%s %.0f for %.0f (%+.1f)'%('B123'[c[0]],'-123H'[c[1]],100*v/m,100*p,z))
        if verbose: print('%-22s n %4d  new: worst %+.2f%s | old: worst %+.2f, %d of %d cells past one%s'%(nm,n,w[0],' '+a['how'] if a.get('how') else '',w[1],len(mis[1]),len(a['c']),''.join('\n      NEW MISS '+x for x in mis[0])))
    print('cells %d; past one error: new %d, old %d'%tuple(tot))
if __name__=='__main__':
    P=plays(); ok=np.array([fine(o,e) for o,e in zip(P.occ,P.e)]); print('plays %d, order broken and left out %d %s'%(len(P),(~ok).sum(),P.k[~ok].value_counts().to_dict())); P=P[ok].reset_index(drop=True)
    T=Tab(P); W=json.load(open(H+'/../r24-07b2y3d/arms/y6.json'))['ERR.bases']; out={}; A={}; N=P.groupby(['k','occ','o2']).size(); how={}
    for k in K5:
        out[k]=[[None]*8,[None]*8]
        for occ in range(8):
            for o2 in (0,1):
                D,st,u=T.row(k,occ,o2); assert all(fine(occ,e) for e in D) and abs(sum(D.values())-1)<1e-9; how[k,occ,o2]=st
                L=sorted(([round(p,5)]+[e[0]]+[e[i+1] if occ>>i&1 else None for i in range(3)] for e,p in D.items()),key=lambda r:-r[0]); L[0][0]=round(L[0][0]+1-sum(r[0] for r in L),5); out[k][o2][occ]=L
                if st=='3' and o2==0 or (st=='3' and how[k,occ,0]!='3'): print('chain %s, on %s (own %d+%d): %s'%(k,ON[occ],N.get((k,occ,0),0),N.get((k,occ,1),0),'; '.join(u)))
                n=N.get((k,occ,o2),0)
                if not n: continue
                new=cells(D,occ); ol=cells(old(W,k,occ,o2),occ); got=count(c for e in P.e[(P.k==k)&(P.occ==occ)&(P.o2==o2)] for c in [(j,e[j]) for j in range(4) if j==0 or occ>>(j-1)&1])
                for nm in ((k,ON[occ],'two out' if o2 else 'under'),(k,ON[occ],'any outs'),(k,'WHOLE','')):
                    a=A.setdefault(nm,{'n':0,'c':{},'how':''}); a['n']+=n
                    if nm[2] in('two out','under'): a['how']='step '+st
                    for c in new: v=a['c'].setdefault(c,[0,0,0,0]); v[0]+=n; v[1]+=got.get(c,0); v[2]+=n*new[c]; v[3]+=n*ol[c]
    print('states by step: %s; plays in them %s'%(count(how.values()),{s:int(sum(N.get(q,0) for q in how if how[q]==s)) for s in '123'}))
    B={' '.join(k):v for k,v in A.items() if v['n']>=30}; print('\nTHE TEST: states with 30 plays (B the batter, 1 2 3 the runner from there; >H home)'); judge(B)
    print('\nMen on first and second (and third or not), the man on second home, all kinds: ',end=''); v=np.zeros(4)
    for (k,on,o),a in A.items():
        if on in('12','123') and o=='any outs': v+=a['c'][2,4]
    print('n %d  MLB %.1f  new %.1f  old %.1f'%(v[0],*(100*v[1:]/v[0])))
    print('\nTWO YEARS READ ON THE THIRD: log score a play, tables less the chain everywhere (plus: tables better), and the error over plays'); Y=[2024,2025,2026]; S=[]
    for y in Y:
        t=Tab(P[P.y!=y]); q=P[P.y==y]
        for k,occ,o2,e in zip(q.k,q.occ,q.o2,q.e):
            g=[max(1,sum(1 for _ in cells({},occ))**2)]; a,b=(t.cache.setdefault((k,occ,o2,c),t.row(k,occ,o2,c)[0]).get(e,0) for c in (False,True)) if hasattr(t,'cache') else (t.__dict__.setdefault('cache',{}).setdefault((k,occ,o2,c),t.row(k,occ,o2,c)[0]).get(e,0) for c in (False,True)); S.append((k,y,len([1 for i in range(3) if occ>>i&1]),np.log(.98*a+.02/g[0])-np.log(.98*b+.02/g[0])))
    S=pd.DataFrame(S,columns='k y m d'.split())
    for nm,g in [(k,S[S.k==k]) for k in K5]+[('all',S),('all, somebody on',S[S.m>0])]: print('  %-18s %+.4f (%.4f) n %d; by year %s'%(nm,g.d.mean(),g.d.std()/len(g)**.5,len(g),[round(x,4) for x in g.groupby('y').d.mean()]))
    json.dump(out,open('/root/w/bases747.json','w'))
