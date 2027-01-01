# 7b2y3b2 (733): the five "words, kinds ours makes" rows of the 75, like with like. 717's reader counts MLB's errors on the feed and the relay only (kinds 1 and 2) but EVERY later error of ours; joined made none on
# hits by an infielder, y2 does. Here y2's are counted with errors on hits left out.    python3 -W ignore words733.py >> out/rows733.txt     (after rows733.py gb: reads its packed rows)
import pandas as pd,numpy as np,re,os
o=pd.read_pickle('/root/w/f48-y2.pkl'); H=os.path.dirname(os.path.abspath(__file__)); hit=[c for c in o.columns if c in('hit','ish','res','code')]; h=o['hit'].astype(bool) if 'hit' in o else None; assert h is not None,(hit,list(o.columns))
old={}
for l in open(H+'/../r24-07b2pt2/out/gb-rows.txt'):
    m=re.match(r'F words, kinds ours makes, (\w+)',l)
    if m: old[m.group(1)]=[tuple(map(float,re.match(r'\s*(\S+) \((\S+)\)',s).groups())) for s in l.rsplit(' | ',7)[1:]]
print('the five rows of errors by words, y2 with errors on hits left out, as MLB\'s side is')
for p,n in ((3,'first'),(4,'second'),(5,'third'),(6,'short'),(1,'pitcher')):
    k=(o.qe==p)&(o.qE!=1); N=o.end.eq(p)
    def val(z): v=[z[o.y==s].sum()/N[o.y==s].sum() for s in sorted(o.y.unique())]; q=z.sum()/N.sum(); return 100*q,100*max(np.sqrt(q*(1-q)/N.sum()),np.std(v,ddof=1)/len(v)**.5)
    a,b=val(k),val(k&~h); m,j,jn=old[n][0],old[n][5],old[n][6]; print('  %-8s MLB %.2f (%.2f) | joined %.2f (%.2f) | joinedn %.2f | y2 as read %.2f, hits out %.2f (%.2f): %+.1f errors from joined'%(n,*m,*j,jn[0],a[0],*b,(b[0]-j[0])/np.hypot(b[1],j[1])))
