# 7b2r5: the seasons beside MLB: every running play by outs and field (561's season61.py, whole), then what gates.md adds: tag-ups by field with outs apart, the gates scored, a team-game's totals arm less arm, and double plays on the ground and in the air.
#   python3 -W ignore season75.py DIR ARM [LESS]      (DIR/ARM-104 .. 107 from play50.sh; LESS: the arm it is read against, g4)
import sys,os,glob,subprocess; D,A=sys.argv[1:3]; G=sys.argv[3] if len(sys.argv)>3 else 'g4'; H=os.path.dirname(os.path.abspath(__file__)); subprocess.run([sys.executable,'-W','ignore',H+'/../r24-07b2r4/season61.py',D,A,G],check=True); sys.stdout.flush()
sys.path.insert(0,H+'/../r24-07b2r'); from both import *
S=[int(s) for s in os.environ.get('SEEDS','104,105,106,107').split(',')]; M=mlb(); X={'MLB':M,'2026':M[M.y==2026],A:ours(A,S,D),G:ours(G,S,D)}
def t(d,k,f=None,out=False): d=d[d.kind==k]; d=d if f is None else d[f(d)]; return 100*(d.out.sum()/max(1,d.tried.sum()) if out else d.tried.mean())
print('\ntag-ups by field (left center right), outs apart: tries of 100, outs of 100 tries')
for k in ('f3h','f2t'):
    for o in (0,1):
        for n,d in X.items(): print('  %-4s %d out  %-5s '%(k,o,n)+' | '.join('%5d %3.0f %4.1f'%(((d.kind==k)&(d.outs==o)&(d.pos==p)).sum(),t(d,k,lambda q:(q.outs==o)&(q.pos==p)),t(d,k,lambda q:(q.outs==o)&(q.pos==p),True)) for p in (7,8,9)))
a,g=X[A],X[G]; out=lambda o:lambda d:d.outs==o; fl=lambda p:lambda d:d.pos==p
print('\nthe gates, %s (MLB, ours, within)'%A)
def gate(n,m,u,w): print('  %-52s MLB %s | %s | %s within %s'%(n,' '.join('%.1f'%x for x in m),' '.join('%.1f'%x for x in u),'pass' if all(abs(x-y)<=w for x,y in zip(m,u)) else 'MISS',w)+('' if all(abs(x-y)<=w for x,y in zip(m,u)) else ': '+' '.join('%+.1f'%(y-x) for x,y in zip(m,u))))
def G2(n,k,fs,w,o=False,ref=M): gate(n,[t(ref,k,f,o) for f in fs],[t(a,k,f,o) for f in fs],w)
G2('A1 third to home by outs','f3h',[out(0),out(1)],5); G2('A2 third to home by field','f3h',[fl(7),fl(8),fl(9)],6); G2('A3 third to home, outs of tries','f3h',[None],2,True); G2('A4 second to third, none out','f2t',[out(0)],5); G2('A5 second to third by field, none out','f2t',[lambda d,p=p:(d.outs==0)&(d.pos==p) for p in (7,8,9)],6)
if A[0]=='a': gate('A6 tries on hits less %s (s13 s2h d1h)'%G,[t(g,k) for k in ('s13','s2h','d1h')],[t(a,k) for k in ('s13','s2h','d1h')],3)
else:
    u=lambda f:lambda d:(d.outs<2)&f(d); G2('B1 first to third by field','s13',[fl(7),fl(8),fl(9)],6); G2('B2 first to third u2, air, ground','s13',[u(lambda d:d.la>=10),u(lambda d:d.la<10)],5); G2('B3 second to home by outs, 2026','s2h',[out(0),out(1),out(2)],6,False,X['2026'])
    gate('B4 tries, first to third, second to home',[t(M,k) for k in ('s13','s2h')],[t(a,k) for k in ('s13','s2h')],5); gate('B5 outs of tries, the same',[t(M,k,None,True) for k in ('s13','s2h')],[t(a,k,None,True) for k in ('s13','s2h')],2); G2('B6 outs of tries, first to home on a double','d1h',[None],3,True); print('  B7, B8: sea75.py')
G2('open: second to third, one out','f2t',[out(1)],5); G2('open: second to third, outs of tries','f2t',[None],2,True)
if A[0]!='a': G2('open: first to home on a double','d1h',[None],5)
R={}
for q in (A,G):
    for s in S:
        d=pd.concat([pd.read_csv(f,sep='\t',usecols=['game_pk','events','launch_angle'],low_memory=False) for f in glob.glob('%s/%s-%d/*.tsv.gz'%(D,q,s))]); n=2*d.game_pk.nunique(); e=d[d.events.isin(['double_play','grounded_into_double_play'])]; c=lambda v:(d.events==v).sum()/n; R[(q,s)]=dict(singles=c('single'),doubles=c('double'),triples=c('triple'),dp=len(e)/n,dp_ground=(e.launch_angle<10).sum()/n,dp_air=(e.launch_angle>=10).sum()/n,sacfly=c('sac_fly'))
r=pd.DataFrame(R).T; z=r.loc[A]-r.loc[G]; print('\n%s less %s, a team-game: '%(A,G)+', '.join('%s %+.4f (%.4f)'%(c,z[c].mean(),z[c].std()/len(S)**.5) for c in z))
if A[0]=='a': print('  A7 '+', '.join('%s %s'%(c,'pass' if abs(z[c].mean())<=w else 'MISS') for c,w in dict(singles=.06,doubles=.03,triples=.012,dp=.03).items()))
