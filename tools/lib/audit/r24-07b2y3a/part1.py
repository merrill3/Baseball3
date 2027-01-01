# 7b2y3a part 1: every error by kind on one ruler; reached on error's gap; 176 against 256.   python3 -I -W ignore part1.py > out/part1.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib729 import *
M,O=load(); J=O['joined']; Z=O['off']; nb=~M.bunt
def line(lab,m,f):
    a=cnt(M,m); s='%-44s %5.0f (%s)'%(lab,a[0],' '.join(map(str,a[1])))
    for o in (J,Z): s+=' | %5.0f'%cnt(o,f(o))[0]
    print(s)
no=lambda o:o.what.eq('none')
print('\nA. A league-season of 2,430 games: MLB (2024 2025 2026) | joined | off')
err=M.what.notna(); line('all errors on a ball in play',err,lambda o:o.what.notna()&o.what.ne('foul')); line('  bunts',err&M.bunt,no)
for w,n in (('fumble','fumbled grounder'),('wild','wild throw, the out lost'),('catch','catch of a throw missed'),('drop','dropped in the air'),('feed','feed to second failed (ours, any)'),('hit','on a hit'),('onout','on an out')): line(n,nb&M.what.eq(w),lambda o:o.what.eq(w))
F=M.k.eq('first')&nb; line('outs lost, all',F,lambda o:o.what.isin(['fumble','wild','catch','drop','feed'])); line('  of these for a man ahead of the batter',F&M.b1.gt(1),lambda o:o.what.eq('feed')|o.what.eq('wild')&o.b.gt(1)); line('  batter charged as reached',F&M.roe,lambda o:o.roe)
for b in BALL:
    line('outs lost, '+b,F&M.ball.eq(b),lambda o:o.what.isin(['fumble','wild','catch','drop','feed'])&o.ball.eq(b))
    line('on a hit, '+b,nb&M.what.eq('hit')&M.ball.eq(b),lambda o:o.what.eq('hit')&o.ball.eq(b))
print('\nB. By who, a league-season (P C 1B 2B 3B SS LF CF RF)')
def who(d,w,m=True): f=2430/d.game_pk.nunique(); return (d[d.what.isin(w)&m].groupby('by').size()*f).reindex(range(1,10)).fillna(0).round(0).astype(int).tolist()
for w in (['fumble'],['wild'],['catch'],['drop'],['feed'],['hit'],['onout']): print('%-8s MLB %s | joined %s | off %s'%(w[0],who(M,w,nb),who(J,w),who(Z,w)))
print('on a hit, MLB by kind (F misplay, T throw, C catch):',{k:who(M[M.E.eq(k)],['hit'],nb) for k in 'FTC'})
print('\nC. Plays without a ball in play, MLB from the codes, a league-season')
A=pd.read_pickle('/root/w/retro.pkl'); A=A[A.type=='regular']; A['y']=A.gid.str[3:7]; G=A.groupby('y').gid.nunique(); e=A.ev.str.replace(r'[!?#]','',regex=True); h=e.str.split('.').str[0]; X=h.str.contains(r'E\d')|e.str.contains(r'E\d')
def c2(lab,m,our): n=(A[m].groupby('y').size().reindex(G.index).fillna(0)*2430/G); print('%-44s %5.0f (%s) | %s'%(lab,A[m].shape[0]*2430/G.sum(),' '.join('%.0f'%v for v in n),' | '.join('%.0f'%(o.attrs['X'][our]*2430/o.attrs['X']['games']) if our else '-' for o in (J,Z))))
st=h.str.match(r'(?:K\+|W\+|IW\+)?(?:SB|CS)'); po=h.str.match(r'(?:K\+|W\+)?PO'); c2('steal throw',st&X,'sbe'); c2('  the steal made, a base more on the error',h.str.match(r'(?:K\+|W\+|IW\+)?SB')&X,'sbe'); c2('  the out on the steal lost to it',h.str.match(r'(?:K\+|W\+|IW\+)?CS')&X,None); c2('pickoff throw',po&X,'poe'); c2('wild pitch, passed ball, other advance, with an error',h.str.match(r'(?:K\+|W\+|IW\+)?(?:WP|PB|OA|DI|BK)')&X,None); c2('foul fly dropped',h.str.match(r'FLE'),'fe'); c2('strikeout or walk with an error otherwise',h.str.match(r'(?:K|W|IW|HP)')&~h.str.match(r'(?:K\+|W\+|IW\+)(?:SB|CS|PO|WP|PB|OA|DI)')&X,None); c2('interference by the catcher',h.str.match(r'C(?:/|$)'),None)
print('\nD. Reached on error a game: the gap by kind (both as the batter charged on by the error; MLB with bunts)')
g=lambda o,m:m.sum()/o.game_pk.nunique(); T=[0,0,0]; rows=[('bunts',M.bunt,lambda o:no(o))]
for w in ('fumble','wild','catch','drop'):
    for n,q in (('1',[1]),('1B',[3]),('2B',[4]),('3B',[5]),('SS',[6])) if w in ('fumble','wild') else (('infield',[1,2,3,4,5,6]),('outfield',[7,8,9])): rows.append((w+' '+n,nb&M.what.eq(w)&M.by.isin(q),lambda o,w=w,q=q:o.what.eq(w)&o.by.isin(q)))
rows.append(('fumble, wild: catcher',nb&M.what.isin(['fumble','wild'])&M.by.eq(2),lambda o:o.what.isin(['fumble','wild'])&o.by.eq(2)))
tot=[g(M,M.roe),g(J,J.roe),g(Z,Z.roe)]
for n,m,f in rows:
    a=[g(M,m&M.roe),g(J,f(J)&J.roe),g(Z,f(Z)&Z.roe)]; T=[x+y for x,y in zip(T,a)]; print('  %-22s MLB %.3f (%s) joined %.3f off %.3f | gap to joined %+.3f'%(n,a[0],' '.join('%.3f'%v for v in [g(M[M.y==y],(m&M.roe)[M.y==y]) for y in sorted(M.y.unique())]),a[1],a[2],a[0]-a[1]))
print('  all rows %.3f %.3f %.3f; all plays %.3f %.3f %.3f'%(*T,*tot)); print('  first-out errors written as a choice, a game: MLB %.3f; feed, joined %.3f'%(g(M,nb&M.k.eq('first')&~M.roe),g(J,J.what.eq('feed'))))
print('\nE. 176 and 256: an infielder\'s, pitcher\'s or catcher\'s error on a hit, cut by cut, a league-season')
x=M.what.eq('hit')&M.by.le(6); col=M.home_team.eq('COL')
for n,m in (('all',x),('bunts out',x&nb),('catcher out',x&nb&M.by.ne(2)),('and had first by men 1 to 6',x&nb&M.by.ne(2)&M.pos.le(6)),('and under 10 degrees',x&nb&M.by.ne(2)&M.pos.le(6)&M.launch_angle.lt(10)),('and Coors out (not re-scaled)',x&nb&M.by.ne(2)&M.pos.le(6)&M.launch_angle.lt(10)&~col)): a=cnt(M,m); print('  %-34s %5.0f %s'%(n,a[0],a[1]))
print('  any error on the play by men 1 to 6, not only the first:',round(cnt(M,M.hit&(M['ne'].gt(0)))[0]),'all men')
