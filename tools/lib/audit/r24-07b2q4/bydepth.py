# 7b2q4 part 3: the runner's and the defense's rows by where short or second (whoever had the ball) stood: in, half way, back. 0 or 1 out; plays where the inning ended on others left out.   python3 -I -W ignore bydepth.py > out/bydepth.txt
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib639 import *
s=pd.read_pickle('/root/w/s639.pkl')[['game_pk','at_bat_number','at','d','pos']].rename(columns={'pos':'sp','d':'dp'}); M=mlb().merge(s,on=['game_pk','at_bat_number']); M=M[(M.outs<2)&(M.pos==M.sp)]; O=ours(); O=O[(O.outs<2)&O.pos.isin((4,6))]; X=M[M.pos.isin((4,6))]
def row(n,x,k):
    c='r%d'%k; x=x[x[c]!='over']; go=x[x[c].isin(['up','out'])]; f=lambda z:pct(z,c,'up')+pct(z,c,'out'); print('  %-42s %4d | goes %5.1f (%.1f) by year %s | out of 100 who go %5.1f | held %5.1f up %5.1f out %5.1f (%.1f) | defense: first %5.1f him %5.1f none %5.1f error %4.1f'%(n,len(x),f(x),err(x,f),' '.join('%3.0f'%f(x[x.y==y]) for y in sorted(x.y.unique())),pct(go,c,'out'),pct(x,c,'held'),pct(x,c,'up'),pct(x,c,'out'),err(x,lambda z:pct(z,c,'out')),pct(x,'d','first'),pct(x,'d','him'),pct(x,'d','none'),pct(x,'d','error')))
for st,k in (('3',3),('13',3),('23',3),('23',2)):
    for u in (0,1):
        print('ON %s, %d out, man on %d; the ball to short or second'%(st,u,k)); m=X[(X.st==st)&(X.outs==u)]
        for a in ('in','half','back'): 
            if (m['at']==a).any(): row(a,m[m['at']==a],k)
        o=O[(O.st==st)&(O.outs==u)]; row('ours',o,k)
print('ON 2, by who and side'); 
for p in (4,6): row('MLB %d'%p,X[(X.st=='2')&(X.pos==p)],2); row('ours',O[(O.st=='2')&(O.pos==p)],2)
print('ALL WITH A MAN ON THIRD, by depth and speed off the bat'); m=X[X.st!='2']
for a in ('in','half','back'):
    for lo,hi in ((0,75),(75,90),(90,125)): x=m[(m['at']==a)&m.ev.between(lo,hi,inclusive='left')]; row('%s, %d to %d'%(a,lo,hi),x,3)
    x=m[m['at']==a]; 
    for n,g in (('at him, within 8 deg',x[(x.dir-np.where(x.pos==4,13,-13)).abs()<8]),('farther',x[(x.dir-np.where(x.pos==4,13,-13)).abs()>=8])): row('%s, %s'%(a,n),g,3)
print('THIRD BASEMAN\'S AND FIRST BASEMAN\'S, by depth (in: under 97 ft)'); m=M[M.pos.isin((3,5))&(M.st!='2')]
for p in (3,5):
    for n,x in (('in',m[(m.pos==p)&(m.dp<97)]),('back',m[(m.pos==p)&(m.dp>=97)])): row('%s, %s'%({3:'first',5:'third'}[p],n),x,3)
print('A HIT, of 100 balls charged to short or second, man on third, 0 or 1 out (outs, errors and hits through)'); q=pd.read_pickle('/root/w/s639.pkl'); q=q[(q['at']!='')&(q.occ>=4)&(q.occ<7)&(q.outs<2)]
for a in ('in','half','back'): x=q[q['at']==a]; f=lambda z:100*z.hit.mean(); print('  %-5s %4d %5.1f (%.1f) by year %s'%(a,len(x),f(x),err(x,f),' '.join('%.0f'%f(x[x.y==y]) for y in (2024,2025,2026))))
