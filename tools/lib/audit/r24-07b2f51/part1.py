# 7b2f51 (719): part 1. Proof, then MLB's and t15's rows by the ball's feet from second, and our seconds.   python3 -I -W ignore part1.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib51 import *
proof([ARM]); M=M_(); O=O_(ARM); F=open(OUT+'part1.txt','w')
BF=[(0,8),(8,15),(15,22),(22,30),(30,45)]; SPD=[('all',(0,200)),('<75',(0,75)),('75+',(75,200))]; W_=[('2B',4),('SS',6),('both',[4,6])]
def c(m,o,f):
    a,b=(sh(z,z[f]) if len(z)>20 else None for z in (m,o))
    if not a or not b: return '   too few %d %d'%(len(m),len(o))
    e=best(a,b); return '%5.1f(%s)%4.1f %5.1f(%s)%4.1f %+5.1f%s n%d,%d'%(a[0],' '.join('%.0f'%x for x in a[2]),a[1],b[0],' '.join('%.0f'%x for x in b[2]),b[1],b[0]-a[0],'*' if abs(b[0]-a[0])>2*e else '',len(m),len(o))
print('cells: MLB (years) error, ours (seasons) error, less MLB (* past two errors), balls',file=F)
for w,p in W_:
    for s,e in SPD:
        for f in BF:
            m,o=M[sel(M,p,e,f)],O[sel(O,p,e,f)]; mg,og=m[m.went],o[o.went.astype(bool)]; mo,oo=mg[mg.out2],og[og.out2.astype(bool)]
            print('%-4s %-3s %2d-%d | two %s | gone %s | out %s | RO himself %s | RO himself two %s | RO fed two %s'%(w,s,*f,c(m,o,'two'),c(m,o,'went'),c(mg,og,'out2'),c(mg,og,'self'),c(mo[mo.self],oo[oo.self.astype(bool)],'two'),c(mo[~mo.self],oo[~oo.self.astype(bool)],'two')),file=F)
print('\nours, seconds 10th 50th 90th: pick-up to ball at second; ball at second to release (relays)',file=F)
r=O[O.rl&O.end.isin([4,6])]
for w,p in W_:
    for f in BF:
        z=r[sel(r,p,f=f)]; t=[]
        for n,k in (('carried',z.car==1),('fed',z.car!=1)):
            y=z[k]; t.append('%s n%d '%(n,len(y))+(' / '.join(' '.join('%.2f'%x for x in np.percentile(q,[10,50,90])) for q in (y.tball-y.up,y['rel']-y.tball)) if len(y)>20 else 'too few'))
        print('%-4s %2d-%d | '%(w,*f)+' | '.join(t),file=F)
F.close()
