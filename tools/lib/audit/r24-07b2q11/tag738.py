# 7b2q11 parts 0 and 4: the three checks; the tag play beside the force at the same race.   python3 -I -W ignore tag738.py > out/tag.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import race738 as R; from lib738 import *
M=mlb(); T=M[M.occ<7]; G=7288; per=2430/G*30/29   # a league-season, Denver's parks out
print('0a. STARTS, 0 or 1 out (the man who got the ball): corners under their own line; short and second in (under 118 ft), half way')
s=pd.read_pickle('/root/w/s639.pkl'); s=s[(s.outs<2)&(s.occ>=4)]
for o,n in ((4,'third'),(6,'second and third'),(5,'first and third'),(7,'loaded')):
    for u in (0,1): x=s[(s.occ==o)&(s.outs==u)]; c=x[x.pos.isin((3,5))]; m=x[x.pos.isin((4,6))]; a,b=c.under.mean(),(m['at']=='in').mean(); h=(m['at']=='half').mean(); print('  %-17s %d out: corners in %5.1f (%.1f) of %d; middle in %5.1f (%.1f), half %5.1f of %d; corners in beyond the middle (in or half) %5.1f'%(n,u,100*a,100*(a*(1-a)/len(c))**.5,len(c),100*b,100*(b*(1-b)/len(m))**.5,100*h,len(m),100*(a-b-h)))
print('0b. OUTS ON A RUNNER NOT FORCED, a season: at home %.0f, of them three fielders or one twice %.0f; the man on third put out back at third %.0f; the man on second at third %.0f, of them in a rundown %.0f. By year at home %s'%(per*(T.x3==4).sum(),per*((T.x3==4)&(T.rd3==1)).sum(),per*(T.x3.isin((3,))).sum(),per*((T.x2==3)&(T.occ==6)).sum(),per*((T.x2==3)&(T.occ==6)&(T.rd2==1)).sum(),[int((T[T.y==y].x3==4).sum()*30/29) for y in (2024,2025,2026)]))
print('0c. LINE 6, balls to short or second with a start: of 100 the man on third goes, hits in | hits out (plays, hits among them)')
for o,n in ((4,'third'),(6,'second and third'),(5,'first and third')):
    for w,c in (('back',['back']),('in or half',['in','half'])):
        for u in (0,1): x=T[(T.occ==o)&(T.outs==u)&T.pos.isin((4,6))&T['at'].isin(c)]; g=(x.e3==4)|(x.x3==4); print('  %-17s %-10s %d out: %5.1f | %5.1f (%d, %d)'%(n,w,u,100*g.mean(),100*g[x.hit==0].mean(),len(x),(x.hit==1).sum()))
K=R.flight(ours('joined')); F=R.xm(M[M.occ==7],K); D=R.xm(T,K); U=float(sys.argv[1]) # the share of bases-loaded all-safe choices thrown home (see the report)
print('4. OUT OF 100 THROWS HOME: none of the all-safe choices counted as throws home | %.2f of them (force), all of them (tag) | all'%U)
def cnt(x,w): h=(x['to']==4); o=(h&x.hout).sum(); u=(x['to']==-1).sum(); n=h.sum(); return o,n,n+w*u,n+u
def line(n,x,w): o,a,b,c=cnt(x,w); e=100*(o/b*(1-o/b)/b)**.5 if b else 0; print('  %-44s %5.1f | %5.1f (%.1f) | %5.1f of %d throws and %d choices'%(n,100*o/max(a,1),100*o/max(b,1),e,100*o/max(c,1),a,c-a))
TG=D[D.occ.isin((4,6))]; C=D[D.occ==5]
for n,x,w in (('force',F,U),('tag, third alone; second and third',TG,1.),('tag, first and third',C,U)):
    line(n,x,w); [line('   %d'%y,x[x.y==y],w) for y in (2024,2025,2026)]; [line('   %d out'%o,x[x.outs==o],w) for o in (0,1)]
q=pd.concat([F,TG]); q=q[q['to'].isin((4,-1))]; E=[-9]+list(q.x_.quantile([.25,.5,.75]).round(2))+[9]
for lo,hi in zip(E,E[1:]): print('  race x %.2f to %.2f'%(lo,hi)); [line('   '+n,x[(x.x_>=lo)&(x.x_<hi)],w) for n,x,w in (('force',F,U),('tag',TG,1.))]
for g,c in (('pitcher, catcher',lambda x:x.pos<3),('first, third',lambda x:x.pos.isin((3,5))),('second, short',lambda x:x.pos.isin((4,6))),('under 85 mph',lambda x:x.ev<85),('85 and up',lambda x:x.ev>=85)): print('  '+g); [line('   '+n,x[c(x)],w) for n,x,w in (('force',F,U),('tag',TG,1.))]
def lg(u):
    a=pd.concat([F.assign(t=0.,w=np.where(F['to']==-1,u,1.)),TG.assign(t=1.,w=1.)]); a=a[a['to'].isin((4,-1))]; X=np.column_stack([np.ones(len(a)),a.x_-1,a.t]); y=(a.hout&(a['to']==4)).values*1.; b=np.zeros(3)
    for _ in range(40): p=1/(1+np.exp(-X@b)); H=(X*(a.w.values*p*(1-p))[:,None]).T@X; b=b+np.linalg.solve(H,X.T@(a.w.values*(y-p)))
    e=np.sqrt(np.diag(np.linalg.inv(H))); return b,e,len(a)
for u in (0.,U,1.): b,e,n=lg(u); print('  one line, %.2f of the force choices home: a second of race %+.2f (%.2f), a tag %+.2f (%.2f) in log odds, %d plays'%(u,b[1],e[1],b[2],e[2],n))
