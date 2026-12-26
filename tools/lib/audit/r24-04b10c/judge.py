# 4b10c's table from seasons: swings by height over the plate (99 cells; those with 1,000+ of ours), beside the plate, high curves at 3-1, called strikes by inch on raw heights, misses a swing by group and height, hard contact by height.   python3 judge.py CACHE NAME=DIR,.. ..
from eyes import *; import ump
def side(d): x=d.x.abs().values; m=(d.z>1.6)&(d.z<3.5)&(x>=.6)&(x<2.2); i=(G[d.t.values[m]]*3+d.s.values[m])*7+np.digitize(x[m],[.6,.83,1.0,1.2,1.4,1.7,2.2])-1; n=np.bincount(i,minlength=63); return 100*np.bincount(i,d.sw.values[m],63)/np.maximum(n,1),n
def hc(d,hi=True): q=d[(d.t==5)&(d.b==3)&(d.s==1)&(d.x.abs()<.83)&d.z.between(3.2,4.2)]; return 100*q.sw.mean(),len(q),100*d[d.t.isin([3,4,5])&(d.b==3)&(d.s==1)&(d.x.abs()<.83)&d.z.between(3.2,4.2)].sw.mean()
ZB=[0,.9,1.6,2.2,2.9,3.5,4.2]
def miss(d): m=(d.sw>0)&d.z.between(0,4.2,inclusive='left'); i=G[d.t.values[m]]*6+np.digitize(d.z.values[m],ZB)-1; return 100*np.bincount(i,d.miss.values[m].astype(float),18)/np.bincount(i,minlength=18)
def rd(x): d=load(x); k=d['take'].values; q=d[k].reset_index(drop=True); q[['sz_bot','sz_top']]=q[['sz_bot','sz_top']].fillna(2.); return table(d.t.values,d.s.values,d.x.values,d.z.values,d.sw.values),side(d),hc(d),ump.curves(q,[q.cs.values],True),miss(d)
if __name__=='__main__':
    m=rd(sys.argv[1]); print('MLB curves 3.2 to 4.2 ft at 3-1: %.0f %% of %d; all breaking %.0f'%m[2])
    for a in sys.argv[2:]:
        n,x=a.split('='); o=rd(x); (A,_),(B,c)=m[0],o[0]; w=c>1000; e=B-A; i=np.argsort(-abs(e)*w)[:6]; print('=====',n,'| swings by height: gap %.2f, worst %.1f, cells over 6: %d of %d |'%(np.average(abs(e),weights=c),abs(e)[w].max(),(abs(e)[w]>6).sum(),w.sum()),' '.join('%s%d@%.1f %.0f/%.0f (%d)'%(GN[j//33],j//11%3,HB[j%11],A[j],B[j],c[j]) for j in i))
        (A,_),(B,c)=m[1],o[1]; w=c>1000; print('  beside the plate: gap %.2f, worst %.1f | curves at 3-1 up high %.0f %% of %d; all breaking %.0f |'%(np.average(abs(A-B),weights=c),abs(A-B)[w].max(),*o[2]),'called by inch, MLB/ours, worst:',' '.join('%s %.1f [%s]'%(s,abs(m[3][s][0]-o[3][s][0]).max(),' '.join('%.0f/%.0f'%v for v in zip(m[3][s][0],o[3][s][0]))) for s in m[3]))
        print('  misses a swing by height (0, .9, 1.6, 2.2, 2.9, 3.5 to 4.2), MLB/ours:',' | '.join(GN[g]+' '+' '.join('%.0f/%.0f'%v for v in zip(m[4][g*6:g*6+6],o[4][g*6:g*6+6])) for g in range(3)))
        if '-v' in sys.argv[0:1] or os.environ.get('V'):
            for j in range(9): print('   ',GN[j//3],j%3,' '.join('%.0f/%.0f'%v for v in zip(m[0][0][j*11:j*11+11],o[0][0][j*11:j*11+11])))
