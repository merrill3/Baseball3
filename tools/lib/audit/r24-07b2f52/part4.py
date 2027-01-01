# 7b2f52 (720), part 4: first only, under two outs, 714's flags: a, by the batter's side; b, the hole side at 30 to 45 ft, 75 up.   python3 -I -W ignore part4.py
import os,sys; H=os.path.dirname(os.path.abspath(sys.argv[0])); sys.path.insert(0,os.path.join(H,'../r24-07b2f45')); from lib45 import *
m=M_(); o=O_('t16f'); F=open(os.path.join(H,'out/part4.txt'),'w')
def both(*a): print(*a); print(*a,file=F)
both('has side:', 'L' in m, 'L' in o,'| bearing MLB',[c for c in m.columns if c in ('px','pz','g','x','z','tx','ty')],'ours',[c for c in o.columns if c in ('px','pz','g','x','z','y')])
def one(d,c): a=sh(d,d[c]); return a
U={0:spots(m.assign(sx=m.sx,sy=m.sy),1),1:spots(o,0)}
E5=(1,3,4,5,6); tot={}
for l in (0,1):
    for p,n in [(3,'first'),(4,'second'),(5,'third'),(6,'short'),(1,'pitcher'),(0,'all five')]:
        v=[]
        for d in (m,o): b=d[(d.L==l)&d.end.isin(E5)]; q=b[b.end==p] if p else b; a=one(q,'two'); v+=[a,len(q)/len(b)]
        tot[l,p]=100*0+v[0][0]*v[1],v[2][0]*v[3]; both('RL'[l]+'HB %-9s two of 100: MLB %.1f (%s) %.1f | t16f %.1f (%s) %.1f | %+.1f%s | share of chances %.1f, %.1f | part of the side\'s two of 100: %.1f, %.1f'%(n,v[0][0],' '.join('%.0f'%x for x in v[0][2]),v[0][1],v[2][0],' '.join('%.0f'%x for x in v[2][2]),v[2][1],v[2][0]-v[0][0],'*' if abs(v[2][0]-v[0][0])>2*np.hypot(v[0][1],v[2][1]) else '',100*v[1],100*v[3],*tot[l,p]))
both('b. 30 to 45 ft from second, 75 up; hole side: farther from the middle than his mean standing bearing, first only, by side')
for p,n,j in ((4,'second',1),(6,'short',3)):
    for w in ('hole','bag'):
        v=[]
        for i,d in enumerate((m,o)):
            sb=U[i][d.L.values,1,j,0]; g=np.abs(d.g.values)*np.sign(d.g.values*sb); k=(d.end==p)&(d.ev>=75)&(d.d2>=30)&(d.d2<45); h=g>np.abs(sb); q=d[k&(h if w=='hole' else ~h)]; v.append((len(q),one(q,'two'),one(q,'went'),100*len(q)/k.sum()))
        a,b=v; both('%s %s | balls %d, %d (%.0f, %.0f of 100) | two of 100: MLB %.1f e%.1f t16f %.1f e%.1f %+.1f | gone: %.1f e%.1f, %.1f e%.1f %+.1f'%(n,w,a[0],b[0],a[3],b[3],*a[1][:2],*b[1][:2],b[1][0]-a[1][0],*a[2][:2],*b[2][:2],b[2][0]-a[2][0]))
