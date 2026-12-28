# 7b2r (549), Part 2.5: every link of a runner's trip in ours, in seconds from the bat, 10 25 50 75 90 of 100 (rec49.js's rows); and 2.7, where ours and MLB's runner part on MLB's own balls; and the third-base coach.   python3 -W ignore links.py
from both import *
d=ours(); d['way']=d.atnb-d.atprev; d['spare']=d.true
print('OURS, seconds from the bat (10 25 50 75 90 of 100), seeds 104 to 107')
for k in ('s13','s2h','d1h','f3h','f2t'):
    for n,m in ((('two out',d.outs==2),('under two out',d.outs<2)) if k[0]!='f' else (('under two out',d.outs<2),)):
        x=d[(d.kind==k)&m]; x=x[(x.nb==x.to)]; print('\n%s, %s (%d)'%(KN[k],n,len(x)))
        for c,t in (('t0','he leaves'),('s0','feet off the bag then'),('atprev','at the base before'),('atnb','at the base'),('tp','the ball is picked up (flies: caught)'),('ready','the throw leaves'),('ball','the ball is there'),('spare','seconds to spare'),('dare','he asks')): 
            if x[c].notna().any(): print('  %-38s %s'%(t,pc(x[c])))
