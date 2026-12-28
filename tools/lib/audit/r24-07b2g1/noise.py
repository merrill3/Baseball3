# 7b2g1 part 1.4: how much of the spread in Savant's bat readings can be noise. The ball is the witness: a ball hit squarely goes where the bat points and rises as it climbs, so what the ball does not follow, or follows only through another reading, is noise (or real scatter it doesn't see).   python3 -W ignore noise.py
from lib46 import *
m=real((2024,2025,2026)); m=m[m.p.notna()&m.bat_speed.notna()&m.tl.notna()]
m['u']=np.clip(m.la-m.aa,-70,70); m['lost']=np.clip(1-m.ev/(1.23*m.bat_speed+.2116*m.release_speed),0,.7)
def ols(y,X,names):
    A=np.c_[np.ones(len(y)),X]; b,*_=np.linalg.lstsq(A,y,rcond=None); e=y-A@b; V=np.linalg.inv(A.T@A)*e.var(); return ' '.join('%s %+.3f (%.3f)'%(n,x,s) for n,x,s in zip(names,b[1:],np.sqrt(np.diag(V))[1:])),e.std(),b[1:]
print('1. the ball\'s direction on square balls (lost under 5 %, 5 to 20 degrees over or under the bat no more than 8), by where the bat points and how far in front')
for y in (2024,2025,2026):
  for R in (True,False):
    q=m[(m.y==y)&(m.R==R)&(m.lost<.05)&(m.u.abs()<8)&(m.p.abs()<44)&(m.ad.abs()<22)]
    for X in (['ad'],['front'],['ad','front','ins','u']): t,s,_=ols(q.p.values,q[X].values,X); print('  ',y,'RL'[not R],len(q),t,'| left %.2f'%s)
print('2. the bat\'s direction about its tie with the place in front, pitch height and side, by how squarely it was hit: a true scatter stays the same, a reading\'s error grows with a mishit')
for a,b in ((0,.03),(.03,.08),(.08,.15),(.15,.25),(.25,.4),(.4,.7)):
    q=m[(m.lost>=a)&(m.lost<b)]; r=[ols(q[c].values,q[['front','ins','z','R']].astype(float).values,'front ins z R'.split()) for c in ('ad','aa')]; print('   lost %.2f to %.2f n %d: direction slope %.2f left %.2f | climb slope %.2f left %.2f | both left, corr'%(a,b,len(q),r[0][2][0],r[0][1],r[1][2][0],r[1][1]))
print('3. within one hitter: year, SD of each'); print(m.groupby('y')[['ad','aa','front']].std().round(2).to_string())
print(m.groupby(['y','mo'])[['ad','aa','front','tl']].std().round(2).T.to_string())
