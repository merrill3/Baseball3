# 7b2f2 (7b2f's, with the batters' own speeds): what a low ball that gets through becomes: hits, and doubles and triples of 100 hits an outfielder picks up, by written direction (hits are written where the ball was), and how far out they are picked up. MLB beside the same balls through our field.   python3 -W ignore through.py NAME [T]
from lib import *; n=sys.argv[1]; T=len(sys.argv)>2; L=pd.read_pickle('/root/w/lowT.pkl') if T else mlb(); O=ours(n,L); O['y']=L.y.values[O.i.astype(int)]; f=lambda d:d[(d.y<2026)&(d.b==0)&(d.la<14)]; M,O=f(L),f(O); E=[-46,-42,-38,-32,-24,-12,12,24,32,38,42,46]; s=lambda v,k='%5.1f':' '.join(k%x if x==x else '    .' for x in v); M['w']=M.p if not T else M.w; O['w']=O.sp
print(n,'bases empty, launch -25 to 14 | doubles and triples of 1,000 of these balls: MLB %.1f, ours %.1f'%(1000*M.h.isin([2,3]).mean(),1000*O.h.isin([2,3]).mean()))
for R in (True,False):
    print('\n%s-handed, direction where it was picked up, from '%('Right' if R else 'Left')+s(E[:-1],'%5d')); Z={}
    for t,d in (('MLB',M[M.R==R]),('ours',O[O.R==R])):
        d=d.copy(); d['far']=d.far if t=='MLB' else np.hypot(d.x,d.y_) if 'y_' in d else d.far; h=d[(d.h>0)&(d.pos>=7)]; k=pd.cut(h.w,E,labels=False); q=lambda x:x.reindex(range(11)); x=h.h.isin([2,3]); Z[t]=(q(h.groupby(k).size()).fillna(0)/len(d)*1000,q((100.*x).groupby(k).mean()))
        print('%-5s hits through, of 1,000 '%t+s(Z[t][0])); print('      doubles up of 100 such '+s(Z[t][1]))
    a,b=Z['MLB'],Z['ours']; x=lambda c,r:(c*r/100).fillna(0); print('doubles up of 1,000: MLB %.1f, ours %.1f; from fewer balls through %+.1f, from what they become %+.1f'%(x(*a).sum(),x(*b).sum(),((x(b[0],a[1])-x(*a)).sum()+(x(*b)-x(a[0],b[1])).sum())/2,((x(a[0],b[1])-x(*a)).sum()+(x(*b)-x(b[0],a[1])).sum())/2))
