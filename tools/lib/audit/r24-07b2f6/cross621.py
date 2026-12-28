# 7b2f6k (621): the other file: Savant's page by hitter (every man, every time up, 10 ft squares, nobody on), against the plays' list (only the man the ball went to): the whole spread, squares out, and within a hitter. And which way the left-over leans: toward the ball?   python3 -W ignore cross621.py
import sys; sys.argv=['x']; from scat621 import *; from hp import one; from multiprocessing import Pool; import glob
if __name__=='__main__':
    with Pool(4) as P: h=pd.concat([x for x in P.map(one,sorted(glob.glob('/root/w/hp/*.json'))) if x is not None])
    h=h.dropna(); h['a']=np.degrees(np.arctan2(h.x,h.yy)); h['d']=np.hypot(h.x,h.yy); j=load((2024,2025,2026)); j=j[(j.bs==0)&(j.d>40)]; res=pd.read_pickle('/root/w/res621.pkl'); q=pd.read_pickle('/root/w/q.pkl').drop_duplicates('ab').set_index('ab')
    print('whole spread, feet across, deep, squares out: by hitter page; plays\' list | within a hitter (his own mean out): page; plays | page within a hitter 2024 2025 2026')
    inn=lambda x,c,k:(lambda g:np.sqrt(max((x[c]-g.transform('mean')).pow(2).sum()/(len(x)-g.ngroups)-k,0)))(x.groupby(['y','batter'])[c])
    for p in (5,6,4,3):
        for s in (True,False):
            A,B=h[(h.pos==p)&(h.R==s)].copy(),j[(j.pos==p)&(j.R==s)].copy(); o=[]
            for x in (A,B): x['ac']=np.radians(x.a-x.a.mean())*x.d.mean()
            K=((A,100/12),(B,CV**2)); print('  %s v %s: %s | %s | %s'%(PS[p],'LR'[s],'; '.join('%.1f %.1f'%(sd(x.ac,k),sd(x.d,k)) for x,k in K),'; '.join('%.1f %.1f'%(inn(x,'ac',k),inn(x,'d',k)) for x,k in K),f([inn(A[A.y==y],c,100/12) for c in ('ac','d') for y in (2024,2025,2026)])))
