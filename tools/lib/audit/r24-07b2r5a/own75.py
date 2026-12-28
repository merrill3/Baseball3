# 7b2r5a: season75.py's gates A1 to A7 on our side alone, seed by seed (season75.py needs MLB's plays on the machine; MLB's numbers here are the ones it printed in ../r24-07b2r5/out/season-a5.txt). The rows are ../r24-07b2r/both.py's own.
#   SEEDS=549,.. python3 -W ignore own75.py DIR ARM [LESS]      (/root/w/outparks from ../r24-07b2f2-turn/parks.js)
import sys,os,glob; D,A=sys.argv[1:3]; G=sys.argv[3] if len(sys.argv)>3 else 'g4'; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2r'); from both import *
S=[int(s) for s in os.environ.get('SEEDS','549,550,551,552,553,554').split(',')]; X={(q,s):ours(q,(s,),D) for q in (A,G) for s in S}
def t(d,k,f=None,out=False): d=d[d.kind==k]; d=d if f is None else d[f(d)]; return 100*(d.out.sum()/max(1,d.tried.sum()) if out else d.tried.mean())
out=lambda o:lambda d:d.outs==o; fl=lambda p:lambda d:d.pos==p; both=lambda o,p:lambda d:(d.outs==o)&(d.pos==p)
def line(n,k,f=None,o=False,m=None,w=None,less=False):
    a=np.array([t(X[(A,s)],k,f,o)-(t(X[(G,s)],k,f,o) if less else 0) for s in S]); g=np.mean([t(X[(G,s)],k,f,o) for s in S]); P=pd.concat([X[(A,s)] for s in S]); P=P[P.kind==k]; P=P if f is None else P[f(P)]; pool=t(P,k,None,o); z=a.mean()
    print('  %-34s MLB %5s | %5.1f sd %3.1f (seeds %s) | %s %5.1f | n %5d%s | %s'%(n,'' if m is None else '%.1f'%m,z,a.std(ddof=1),' '.join('%.1f'%x for x in a),G,g,len(P) if not o else P.tried.sum(),'' if less else ', pooled %.1f'%pool,'' if w is None else ('pass' if abs(z-m)<=w else 'MISS')+' %+.1f of %s'%(z-m,w)))
N={7:'left',8:'center',9:'right'}
print('%s, seeds %s: the mean of the seasons, their spread (sd), each season; tries of 100 or outs of 100 tries'%(A,S))
for o,m in ((0,79.3),(1,83.5)): line('A1 third to home, %d out'%o,'f3h',out(o),m=m,w=5)
for p,m in ((7,79.6),(8,88.3),(9,77.4)): line('A2 third to home, '+N[p],'f3h',fl(p),m=m,w=6)
line('A3 third to home, outs of tries','f3h',None,True,2.3,2); line('A4 second to third, none out','f2t',out(0),m=39.2,w=5)
for p,m in ((7,13.7),(8,45.9),(9,53.4)): line('A5 second to third 0 out, '+N[p],'f2t',both(0,p),m=m,w=6)
for k in ('s13','s2h','d1h'): line('A6 %s, less %s'%(k,G),k,m=0,w=3,less=True)
line('open: second to third, one out','f2t',out(1),m=26.6,w=5); line('open: second to third, outs of tries','f2t',None,True,3.7,2)
print('  told only:')
for o,m in ((0,1.4),(1,2.7)): line('third to home, outs of tries, %d out'%o,'f3h',out(o),True,m)
for p,m in ((7,2.6),(8,1.2),(9,3.7)): line('third to home, outs of tries, '+N[p],'f3h',fl(p),True,m)
for p,m in ((7,7.5),(8,2.9),(9,2.5)): line('2nd to 3rd 0 out, outs of tries, '+N[p],'f2t',both(0,p),True,m)
for p,m in ((7,7),(8,33),(9,38)): line('second to third 1 out, '+N[p],'f2t',both(1,p),m=m)
def tot(q,s):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=['game_pk','events','bat_score','post_bat_score'],low_memory=False) for f in glob.glob('%s/%s-%d/*.tsv.gz'%(D,q,s))]); n=2*d.game_pk.nunique(); c=lambda *v:d.events.isin(v).sum()/n
    return dict(runs=(d.post_bat_score-d.bat_score).sum()/n,singles=c('single'),doubles=c('double'),triples=c('triple'),dp=c('double_play','grounded_into_double_play'),sacfly=c('sac_fly'))
R=pd.DataFrame({(q,s):tot(q,s) for q in (A,G) for s in S}).T; z=R.loc[A]-R.loc[G]; W=dict(singles=.06,doubles=.03,triples=.012,dp=.03)
print('a team-game, %s, %s, less (error by season; seeds):'%(A,G))
for c in z: print('  %-8s %.4f %.4f %+.4f (%.4f; %s)%s'%(c,R.loc[A][c].mean(),R.loc[G][c].mean(),z[c].mean(),z[c].std()/len(S)**.5,' '.join('%+.3f'%x for x in z[c]),'' if c not in W else ' | A7 '+('pass' if abs(z[c].mean())<=W[c] else 'MISS')+' within %s'%W[c]))
