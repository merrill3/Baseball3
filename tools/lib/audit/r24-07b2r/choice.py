# 7b2r (549), Part 1.2, 2.5 to 2.7: MLB's own balls through our field: how often MLB's runner tried and ours would, by our seconds to spare; and how many who tried were out. python3 -W ignore choice.py [NAME]
from same49 import *
d=same(sys.argv[1] if len(sys.argv)>1 else 'o'); A=100
def r(x,c,w=None): w=x.w if w is None else w; return 100*np.average(x[c],weights=w) if w.sum()>0 else np.nan
B=[-9,-1.2,-.9,-.6,-.3,0,.3,.6,.9,1.2,1.5,2,9]
for k in ('s13','s2h','d1h'):
    q=d[d.kind==k]; t=q[q.tried==1]; u=q[q.ugo]; print('\n== %s: plays %d. Tried of 100: MLB %.1f, ours on the same balls %.1f; out of 100 tries: %.1f, %.1f'%(KN[k],q.ab.nunique(),r(q,'tried'),r(q,'ugo'),r(t,'out'),r(u,'uout')))
    for n,g in [('outs',q.groupby('outs')),('field',q.groupby('pos')),('launch',q.groupby(pd.cut(q.la,[-90,0,10,20,30,90]))),('sprint',q.groupby(pd.cut(q.v,[0,25.5,26.5,27.5,28.5,29.5,40]))),('our start (1 two out 2 clear drop 3 halfway 4 held 5 plain)',q.groupby('u_sk'))]: print('  by %s: '%n+' | '.join('%s: %.0f %.0f (%d)'%(i,r(x,'tried'),r(x,'ugo'),x.w.sum()) for i,x in g))
    for two in (0,1):
        y=q[((q.outs==2)*1==two)&q.reach]; c=pd.cut(y.u_true,B); rows=[]
        for i,x in y.groupby(c):
            if x.w.sum()<30: continue
            a,b=x[x.tried==1],x[x.ugo]; rows.append((str(i),x.w.sum(),r(x,'tried'),r(x,'ugo'),r(a,'out') if len(a) else np.nan,r(b,'uout') if len(b) else np.nan))
        print('  '+('two out' if two else 'under two')+', by our seconds to spare: plays | tried MLB, ours | out of 100 tries MLB, ours\n    '+'\n    '.join('%-13s %5d | %3.0f %3.0f | %4.1f %4.1f'%x for x in rows))
