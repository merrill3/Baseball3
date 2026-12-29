# 7b2r7 part 6: hbf and hbm, tag-ups by outs, speed and field; outs in the air and on the ground under two out.   python3 -W ignore tagrows.py > out/tagrows.txt
import sys; sys.path[:0]=['../r24-07b2r']; import both,numpy as np
S=[623,624,625,626]; M=both.mlb(); X={a:both.ours(a,S,'/root/w/r635') for a in ('hbf','hbm')}
F=[('all',lambda d:d.outs<2),('none out',lambda d:d.outs==0),('one out',lambda d:d.outs==1)]+[(n,lambda d,p=p:d.pos==p) for p,n in ((7,'left'),(8,'center'),(9,'right'))]+[('%s ft/s'%n,lambda d,a=a,b=b:(d.v>=a)&(d.v<b)) for n,a,b in (('<26',0,26),('26-27',26,27),('27-28',27,28),('28-29',28,29),('29 up',29,99))]
f=lambda d:'%5.1f %4.1f'%(100*d.tried.mean(),100*d.out.sum()/max(1,d.tried.sum()))
for k,l in (('f3h','HOME'),('f2t','THIRD')):
    print(l+': goes of 100, outs of 100 tries: MLB | hbf | hbm | hbm less hbf, goes (error over seasons)')
    for n,c in F:
        r=[d[(d.kind==k)&c(d)] for d in (M,X['hbf'],X['hbm'])]; z=np.array([100*(r[2][r[2].seed==s].tried.mean()-r[1][r[1].seed==s].tried.mean()) for s in S]); print('  %-10s '%n+' | '.join(map(f,r))+' | %+.1f (%.1f)'%(z.mean(),z.std(ddof=1)/2))
print('FIRST TO THIRD, outs of 100 tries: MLB | hbf | hbm'); 
for n,c in (('in the air, under two out',lambda d:(d.la>=9.5)&(d.outs<2)),('on the ground, under two out',lambda d:(d.la<9.5)&(d.outs<2)),('two out',lambda d:d.outs==2)): print('  %-30s '%n+' | '.join('%.1f'%(100*r.out.sum()/r.tried.sum()) for d in (M,X['hbf'],X['hbm']) for r in [d[(d.kind=='s13')&c(d)]]))
