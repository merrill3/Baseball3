import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v755/turn')
from lib import *
m,o=load('mlb'),load('ours'); M,U=prep(own(m)),prep(own(o))
for q in (M,U): q['b']=np.digitize(q.ad.values,[-20,-7,7,20])
for j,t in enumerate(('other way past 20','7 to 20 other way','within 7','7 to 20 pull','past 20 pull')):
    a=M[M.b.values==j].reset_index(drop=True); o_=[]
    for n,q in (('MLB',a),('ours',U[U.b.values==j].reset_index(drop=True))):
        w=wts(q,a)[0]; ts=tstats(q,w); f=share(q,w,q.res.values==2); h=share(q,w,(q.res.values==1)&(q.la.values>=25)&(q.la.values<50)); h2=share(q,w,(q.res.values==1)&(q.la.values>=50))
        o_.append('%s fair %.1f>%.1f, foul 25-50 %.1f>%.1f, 50 up %.1f>%.1f, turn SD %.1f>%.1f (%.2f)'%(n,f[2],f[6],h[2],h[6],h2[2],h2[6],ts[2]['sd'],ts[6]['sd'],ts[6]['sd']/ts[2]['sd']))
    print(' %-20s'%t,' | '.join(o_))
