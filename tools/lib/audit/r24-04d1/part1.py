# 4d1 (739) part 1: the edge whole and in its four parts, home hitters less visiting (so visiting pitchers less home ones).   python3 -I part1.py NAME
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib739 import *
n=sys.argv[1]; d=load(n); MLB=not ours(n); sys.stdout=open(OUT+'part1-%s.txt'%n,'w'); print(n,'balls in play a game',bips(d))
P=pas(d); S,O=sws(d); P['po2']=P.po; IN=((1,1),(2,2),(3,3),(4,6),(7,8),(9,30)); inn=lambda q,a:q[q.inning.between(*a)]
g=lambda q:', '.join('%s %s'%(c[1:],gap(q,c)) for c in('rk','rb','rw','rc'))
for c,k in (('k',100.),('bb',100.),('w',1000.)): P['u'+c]=k*P[c].astype(float)
print('W raw: k %s, bb %s, w %s'%tuple(gap(P,c,2) for c in('uk','ubb','uw')),'| innings 1-8: k %s, bb %s, w %s'%tuple(gap(P[P.inning<9],c,2) for c in('uk','ubb','uw')),'| own levels, innings 1-8:',g(P[P.inning<9]))
print('W by year, raw 1-8:',' | '.join('%s k %s bb %s w %s'%(y,*(gap(q,c) for c in('uk','ubb','uw'))) for y,q in P[P.inning<9].groupby('y')))
print('W by inning',IN,':',' | '.join(g(inn(P,a)) for a in IN)); print('W share of plate appearances by inning:',' '.join('%.3f'%(len(inn(P,a))/len(P)) for a in IN))
st=P[P.sp]; reg=st[st.st_sh>.7]; op=st[st.st_sh<.3]; print('W 1st inning, regular starters:',g(reg[reg.inning==1]),'| openers:',g(op[op.inning==1])); print('W starters',g(st),'| relievers',g(P[~P.sp]))
print('W starters by batters faced',BF,':',' | '.join(g(st[st.bf.between(a,b)]) for a,b in BF)); f1=st[st.bf==1]; print('W first batter, strikeouts raw: home hitters %.1f, visitors %.1f'%tuple(100*f1[f1.h==h].k.mean() for h in(1,0)),'| and inning 2-3 edge',g(P[P.inning.between(2,3)]),'| batters 6-9',g(st[st.bf.between(6,9)]))
sS=S[S.sp&S.bf.notna()]; rel=S[~S.sp&S.bf.notna()]
def rows(l,q,c,cells,nn=1):
    sp=[('even',q[q.game_pk%2==0]),('odd',q[q.game_pk%2==1])]+[(str(y),x) for y,x in q.groupby('y')]
    print(l); [print('   %-5s'%a,' | '.join(gap(cells(x,k),c,nn) for k in range(NC))) for a,x in [('all',q)]+sp]
NC=5; rows('a visiting hitters\' misses a swing (home less visiting), starters, batters 1-3 | 4-5 | 6-9 | 10-18 | 19-27',sS,'rm',lambda x,k:x[x.bf.between(*BF[k])]); print('   each side alone, visiting then home:',' ; '.join(' | '.join(f(x,'rm') for a,b in BF for x in [sS[(sS.h==h)&sS.bf.between(a,b)]]) for h in(0,1)),'| relievers, batters 1-3',gap(rel[rel.bf<=3],'rm'),'4+',gap(rel[rel.bf>3],'rm'))
rows("a by the starter's innings 1 | 2 | 3 | 4-6",sS,'rm',lambda x,k:inn(x,IN[k]) if k<4 else x[x.inning>6])
sc=P[P.sp]; rows('b contact, wOBA points (home hitters less visitors), starters, batters 1-3 | 4-5 | 6-9 | 10-18 | 19-27',sc,'rc',lambda x,k:x[x.bf.between(*BF[k])],0)
T=d[d.sp&(d.pitch_type=='FF')]; b=T[T.pn.between(26,50)].groupby(['game_pk','pitcher']).release_speed.mean().rename('b'); T=T.join(b,on=['game_pk','pitcher']); T['dv']=T.release_speed-T.b
PC=((1,5),(6,10),(11,15),(16,25),(26,50)); rows('b four-seam mph against the start\'s pitches 26-50, visiting starters less home, pitches 1-5 | 6-10 | 11-15 | 16-25 | 26-50',T,'dv',lambda x,k:x[x.pn.between(*PC[k])],2)
U=d[d['take']&(d.e.abs()<=2)].copy(); U['f']=100.*U.cs; U['ru']=U.f-U.groupby(['y',(U.e*2).round(),'stand','pitch_type','balls','strikes']).f.transform('mean'); rows('d called strikes on takes within 2 in of the edge, home less visiting: inside 2-1 | 1-0 | outside 0-1 | 1-2 | all four',U,'ru',lambda x,k:x if k==4 else x[(x.e>k-2)&(x.e<=k-1)],2); print('   by inning 1, 2-3, 4-6, 7-8:',' | '.join(gap(U[U.inning.between(a,b)],'ru',2) for a,b in((1,1),(2,3),(4,6),(7,8))),'| takes within 2 in, per 100 pitches %.1f'%(100*len(U)/len(d)))
if MLB and min(d.y)>=2024:
    L=[]
    for y in (2024,2025,2026):
        t=pd.read_csv(W+'/oc/targets-%d.csv.gz'%y,usecols=['game_pk','play_id','inferred_x_in','inferred_z_in','plausible','plate_x_in','plate_z_in']); p=pd.read_csv(W+'/oc/pbp_info-%d.csv.gz'%y,usecols=['game_pk','play_id','vx0','vy0']); t=t.merge(p,on=['game_pk','play_id']); t=t[t.inferred_x_in.notna()&t.plausible.eq(True)&t.vy0.notna()]; L.append(t)
    t=pd.concat(L); m=d[d.vy0.notna()].copy()
    for x in(t,m): x['k1']=(x.vx0*1e4).round(); x['k2']=(x.vy0*1e4).round()
    m=m.merge(t.drop(columns=['vx0','vy0','play_id']).drop_duplicates(['game_pk','k1','k2']),on=['game_pk','k1','k2']); print('c pitches with a target: %d of %d'%(len(m),len(d)))
    m['mx']=(m.plate_x_in-m.inferred_x_in)/12; m['mz']=(m.plate_z_in-m.inferred_z_in)/12; K=['y','pitcher','pitch_type','stand','strikes','balls']; q=m.groupby(K); nn=q.mx.transform('size'); m=m[nn>=10].copy(); q=m.groupby(K); nn=q.mx.transform('size')
    for c in('mx','mz'): m['o'+c]=(m[c]-q[c].transform('mean'))**2*nn/(nn-1)
    m['o']=m.omx+m.omz; m=m[m.o<m.o.quantile(.999)]; m['rt']=50*(m.o/m.groupby(['y','pitcher','pitch_type']).o.transform('mean')-1)
    rows('c miss of the target, % of own (type, side, count), visiting pitchers less home: innings 1 | 2 | 3 | 4-6 | 7 on',m,'rt',lambda x,k:inn(x,IN[k]) if k<4 else x[x.inning>6],2); print('   all innings',gap(m,'rt',2),'even',gap(m[m.game_pk%2==0],'rt',2),'odd',gap(m[m.game_pk%2==1],'rt',2),'| by year',' | '.join('%d %s'%(y,gap(x,'rt',2)) for y,x in m.groupby('y')),'| root mean miss ft %.3f'%(m.o.mean()**.5)); s=m[m.sp]; print('   starters by pitch',PC,'each side, visiting then home starters:',' ; '.join(' | '.join(f(s[(s.h==h)&s.pn.between(a,b)],'rt') for a,b in PC) for h in(1,0)))
    m[['game_pk','y','h','inning','sp','mx','mz','plate_x','plate_z','balls','strikes']].to_pickle(W+'/oc/matched.pkl')
