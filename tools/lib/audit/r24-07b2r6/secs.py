# 7b2r6: the reader's seconds to spare less the game's own (hbf, eight seasons), play by play, tag-ups and two-out hits: where the control's miss comes from.   python3 -W ignore secs.py > out/secs.txt
from truth import *
d=raw('hbf'); f=true_(d[FC],d.sx.values,d.sy.values); f['tru']=d.true.values; f['r']=f.m0+.45*f.ramp+np.where(f.to==4,.53,0); f['e']=f.r-f.tru
print('TAG-UPS, his true start: reader less game (mean, sd, error)')
g=lambda n,x:print('  %-34s %+.3f sd %.3f (%.3f) [%d]'%(n,x.e.mean(),x.e.std(),x.e.std()/max(1,len(x))**.5,len(x)))
for to in (4,3):
    q=f[f.to==to]; g('to %d all'%to,q)
    for a,b in ((0,.001),(.001,.33),(.33,.66),(.66,.999),(.999,2)): g('to %d turn share %.2f to %.2f'%(to,a,b),q[(q.ramp>=a)&(q.ramp<b)])
    for a,b in ((-9,0),(0,.5),(.5,1),(1,9)): g('to %d game\'s seconds %.1f to %.1f'%(to,a,b),q[(q.r>=a)&(q.r<b)])
x=ourhit('hbf',S,D); O,ab,n=tossed('hbf',S,D); T=O.drop_duplicates('id').set_index('id'); x['r']=x.m0+.45*x.ramp+.33+np.where(x.kind=='s2h',.53,0)
for w in ('all tosses','held or not weighed'):
    W=x.w if w=='all tosses' else 1.; z=x.assign(w_=W,wr=W*x.r,wp=W*x.ramp).groupby('id')[['w_','wr','wp']].sum(); z['r']=z.wr/z.w_; z['ramp']=z.wp/z.w_; z['tru']=T.tru.reindex(z.index); z['kind']=T.kind.reindex(z.index); z['e']=z.r-z.tru; print('TWO-OUT HITS, '+w)
    for k in ('s13','s2h'):
        q=z[z.kind==k]; g(k,q)
        for a,b in ((0,.2),(.2,.4),(.4,.6),(.6,.8),(.8,1.1)): g('%s turn share %.1f to %.1f'%(k,a,b),q[(q.ramp>=a)&(q.ramp<b)])
