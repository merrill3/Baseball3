# 7b2f38b (707b), part 3 items 1 and 3: errors by man (raw counts, low balls), the failed feed's ends, first and third with nobody out, errors and runs a game.   python3 -I -W ignore read38.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib38b import *
AR=['t12b','t12bn',os.environ.get('NEW','t13')]; proof(AR); M=mlb38(); m6=mlb26(); O={a:ours38(m6,a) for a in AR}; N=dict(nm); N[1]='pitcher'
def rt(k,n,y): v=[100*k[y==s].sum()/n[y==s].sum() for s in np.unique(y)]; p=k.sum()/n.sum(); return 100*p,100*max(np.sqrt(p/n.sum()),np.std(v,ddof=1)/100/np.sqrt(len(v))),v
def say(t,m,b): print('%-24s MLB %.2f (%.2f) %s | '%(t,m[0],m[1],' '.join('%.2f'%x for x in m[2]))+' | '.join('%s %.2f (%.2f) %s%s'%(a,z[0],z[1],' '.join('%.2f'%x for x in z[2]),'*' if abs(z[0]-m[0])>2*np.hypot(z[1],m[1]) else '') for a,z in b.items()))
print('ERRORS OF 100 BALLS HAD (one error; seasons)')
for p in (3,4,5,6,1):
    H=(M.end==p).values; f=lambda ks:(H&M.err.values)*1+((M.ch==p).values&M.kind.isin(ks).values)*1; z=lambda ks:{a:rt(((o.qm==p)&(o.qE==1)).values*1+((o.qe==p)&((o.q0==1)*1*(1 in ks)+((o.q0==0)&(o.qe>0))*1*(2 in ks)>0)).values*1,((o.qm==p).values*1),o.y.values) for a,o in O.items()}
    for t,ks in (('code (event) only',[]),('A, all',[1,2,3,4]),('B, kinds we make',[1,2])): say(N[p]+' '+t,rt(f(ks),H*1,M.y.values),z([1,2] if ks else []))
    fo=lambda k:((M.ch==p)&(M.kind==k)).sum()/H.sum()*100; print('    the feed: MLB %.2f | '%fo(1)+' '.join('%.2f'%(100*((o.qe==p)&(o.q0==1)).sum()/(o.qm==p).sum()) for o in O.values())+' ; out at second made: MLB %.2f | '%fo(2)+' '.join('%.2f'%(100*((o.qe==p)&(o.q0==0)).sum()/(o.qm==p).sum()) for o in O.values()))
T=O[AR[2]]; print('wild feeds left to second, of 100 gone with first only, the four: '+' '.join('%s %.2f'%(a,100*(z.wild&z.end.between(3,6)).sum()/(z.went&z.end.between(3,6)).sum()) for a,z in ((a,FD(o)) for a,o in O.items())))
print('FAILED FEEDS, first only, under two outs, nobody out'); G=lambda d:F1(d)
for t,ps in (('the four',(3,4,5,6)),('pitcher',(1,))):
    m=G(M); m=m[m.end.isin(ps)&m.e.isin(GONE)]; k=(m.e=='fielders_choice'); e=k&(m.cls>0); r=lambda a,b,d:pc(pd.DataFrame(dict(x=a[b].values,y=d.y[b].values)),lambda q:q.x)
    for lab,num,den in (('fails of gone',k,k|True),('error of fails',e,k),('past 2nd of fails',e&m.far,k),('past 2nd of errors',e&m.far,e),('batter 2nd of past',e&m.far&m.b2,e&m.far)):
        w=r(num,den,m); s='%s %-20s MLB %.1f (%.1f) n %d | '%(t,lab,w[0],w[1],den.sum())
        for a,o in O.items():
            o=G(o); o=o[o.end.isin(ps)&o.went]; K=(o.qo==0); Q=K&(o.q0==1)&(o.qe>0); F=K&(o.r0>=3); nu,de={'fails of gone':(K,K|True),'error of fails':(Q,K),'past 2nd of fails':(F,K),'past 2nd of errors':(F&Q,Q),'batter 2nd of past':(F&(o.bt==2),F)}[lab]
            if de.sum()>9: v=r(nu,de,o); s+='%s %.1f (%.1f) n %d%s | '%(a,v[0],v[1],de.sum(),'*' if abs(v[0]-w[0])>2*np.hypot(v[1],w[1]) else '')
        print(s)
print('FIRST AND THIRD, NOBODY OUT, of 100 low balls to the four, first only, nobody out')
m=F1(M); m=m[(m.outs==0)&m.end.between(3,6)]; x=m.f3&~m.home&~m.b2&(m.hit|m.err|(m.e=='fielders_choice'))
P=lambda d,x:pc(pd.DataFrame(dict(x=x.values,y=d.y.values)),lambda q:q.x); D={}
for a,o in O.items(): o=F1(o); o=o[(o.qu==0)&o.end.between(3,6)]; D[a]=(o,(o.qo==0)&(o.r0==3)&(o.bt==1))
say('all',P(m,x),{a:P(*d) for a,d in D.items()}); say('by a failed feed',P(m,x&(m.e=='fielders_choice')),{a:P(d[0],d[1]&(d[0].q0==1)) for a,d in D.items()}); say('by a hit',P(m,x&m.hit),{a:P(d[0],d[1]&(d[0].hit)) for a,d in D.items()}); say('by an error',P(m,x&m.err),{a:P(d[0],d[1]&(d[0].qE==1)) for a,d in D.items()})
print('A GAME, both clubs, box score (read only): errors; runs a team-game')
for a in AR: b=[[float(v) for v in open(W+'s31/%s-%d.f32.b'%(a,s)).read().split()] for s in SE]; print('  ',a,'errors %.3f (%s) | runs %.3f (%s)'%(sum(v[1] for v in b)/sum(v[0] for v in b),' '.join('%.2f'%(v[1]/v[0]) for v in b),sum(v[2] for v in b)/2/sum(v[0] for v in b),' '.join('%.2f'%(v[2]/v[0]/2) for v in b)))
