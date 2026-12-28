# 7b2g4 part 1b: are MLB's humps the ball's, or the way an out's place is read? Hard low balls by 2.5 degrees: tracked, written, balls through alone, by who had them; what the bat says; and our own balls read as MLB's are.   python3 -W ignore hump.py
from lawd import *; D=np.arange(-45,46,2.5); h=lambda v:1000*np.histogram(v[abs(v)<45],D)[0]/(abs(v)<45).sum(); A=sel(mlb(),'low','85 up'); lo=pd.read_pickle('/root/w/g2-low.pkl')[['game_pk','at_bat_number','pos','hit','how']].rename(columns={'how':'hw'}); A=A.merge(lo,on=['game_pk','at_bat_number'],how='left')
print('columns, pull +:',T(D[:-1]+1.25,'%5.0f'))
for R in (True,False):
    a=A[A.R==R]; inf=a.pos.between(3,6); print('\n%s, %d balls, infielders had %.0f of 100'%('right' if R else 'left',len(a),100*inf.mean()))
    for l,v in (('put right',a.land),('  joined alone or outfield',a[(a.hw==1)|~inf].land),('written',a.written),('infielders\', put right',a[inf].land),('infielders\', written',a[inf].written),('through or others, written',a[~inf].written)): print('  %-28s %s'%(l,T(h(v.values),'%5.0f')))
    for p in (3,4,5,6): b=a[a.pos==p]; print('   position %d: %5d balls, put right 10 25 50 75 90 %s | written %s'%(p,len(b),T(b.land.quantile(Q5),'%.0f'),T(b.written.quantile(Q5),'%.0f')))
# the sum in truth can't have edges at the fielders: how rough is each reading (second differences), beside ours and luck's
m=swung((2024,2025)); m=m[(m.la<=9)&(m.ev>=85)]; x=ours('g8a'); x=sel(x,'low','85 up')
rough=lambda v,n:np.abs(np.diff(h(v),2)).mean(); rg=np.random.default_rng(3); print('\nroughness (mean second difference of 2.5 degree shares), and luck\'s on as many balls from a smooth curve')
for R in (True,False):
    o=[]
    for l,v in (('put right',A[A.R==R].land.values),('written',A[A.R==R].written.values),('ours',x[x.R==R].land.values)):
        s=np.convolve(np.pad(h(v),3,mode='edge'),[1/7]*7,'valid'); n=len(v); L=np.mean([np.abs(np.diff(1000*rg.multinomial(n,s/s.sum())/n,2)).mean() for _ in range(20)]); o.append('%s %.1f (luck %.1f)'%(l,rough(v,n),L))
    print('  ','right' if R else 'left',' | '.join(o))
print('\nthe bat alone: MLB\'s tracked direction by 2.5 degrees'); [print('  ',T(h(m[m.R==R].ad.values),'%5.0f')) for R in (True,False)]
