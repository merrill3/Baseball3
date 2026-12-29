# 7b2z part 4: is a lean the club's or the runner's? Two runners of one club, one season; one club, two seasons; a runner who stays and a runner who moves.   python3 -I -W ignore clubs.py > out/clubs.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from links import *
def pr(D,tot,sub,clus,B=600):
    """mean product of two leans within a group 'tot', less the pairs that share 'sub'; runner-season-club units; weights as in lean.py"""
    f=lambda g:(D.groupby(g).agg(a=('A','sum'),b=('W','sum')))
    x=D.groupby(tot+clus if clus[0] not in tot else tot).agg(a=('A','sum'),b=('W','sum')); y=D.groupby(list(dict.fromkeys(tot+sub+clus))).agg(a=('A','sum'),b=('W','sum')); N=(x.a**2).groupby(clus).sum()-(y.a**2).groupby(clus).sum(); Q=(x.b**2).groupby(clus).sum()-(y.b**2).groupby(clus).sum(); N,Q=N.values,Q.values; r=np.random.default_rng(4); k=r.integers(0,len(N),(B,len(N))); return N.sum()/Q.sum(),np.std(N[k].sum(1)/Q[k].sum(1))
if __name__=='__main__':
    d=pd.read_pickle('/root/w/ex.pkl'); d['g']=d.kind.map({**G,'mark':'mark'}); 
    for p,h in (('p','speed left in'),('pv','speed taken out')):
        print('\n'+h.upper()+': as a share of the difference between runner-seasons (1 = all of it), error'); print('  %-18s %-22s %-22s %-24s %-24s %s'%('','two men, one club-season','two men, club, other season','the runner, season to season, same club','... after a move','runner-seasons that moved'))
        for k,n in zip(G5,N5):
            q=d[(d.g==k)&d[p].notna()].copy(); q['e']=q.go-q[p]; q['f']=q[p]*(1-q[p]); u=q.groupby(['who','y','club']).agg(U=('e','sum'),I=('f','sum')).reset_index(); u['U']-=u.U.sum()/u.I.sum()*u.I; t=R(q.assign(kind=k),p,kinds=[k]); V=float(link(*t.parts())[0][0,0]); u['W']=u.I/(1+.4*u.I); m=(u.W*u.U/u.I).sum()/u.W.sum(); u['A']=u.W*(u.U/u.I-m); u['cy']=u.club+u.y.astype(str)
            a=pr(u,['cy'],['who'],['cy']); 
            # one club, other seasons, other men: all pairs in the club, less the same season, less the same man, plus both
            def three(u):
                g=lambda c,v:(u.groupby(c)[v].sum()**2).groupby('club').sum(); return [g(['club'],v)-g(['club','y'],v)-g(['club','who'],v)+g(['club','who','y'],v) for v in ('A','W')]
            N,Q=[x.values for x in three(u)]; r=np.random.default_rng(4); z=r.integers(0,30,(600,len(N))) if len(N)==30 else r.integers(0,len(N),(600,len(N))); b=(N.sum()/Q.sum(),np.std(N[z].sum(1)/Q[z].sum(1)))
            j=u.merge(u,on='who',suffixes=('','2')); j=j[j.y<j.y2]; s=j.club==j.club2; o=[]
            for w in (j[s],j[~s]): N=(w.A*w.A2).groupby(w.who).sum(); Q=(w.W*w.W2).groupby(w.who).sum(); N,Q=N.values,Q.values; z=r.integers(0,len(N),(600,len(N))); o.append((N.sum()/Q.sum(),np.std(N[z].sum(1)/Q[z].sum(1))))
            print('  %-18s '%n+' '.join('%+.2f (%.2f)            '%(x[0]/V,x[1]/V) for x in [a,b]+o)+' %d of %d'%((~s).sum(),len(s)))
    print('\nCLUBS\' STEAL TRIES of 100 chances less expected (speed out): the 30 clubs, by season; how far apart, and season to season'); q=d[(d.g=='steal')&d.pv.notna()]; c=(100*(q.go-q.pv)).groupby([q.club,q.y]).mean().unstack(); print('  sd %s | one season with the next %.2f, %.2f'%(' '.join('%.1f'%x for x in c.std()),c.corr().iloc[0,1],c.corr().iloc[1,2]))
