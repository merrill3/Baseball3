# 7b2r (549), Part 1.1 and 2.5: the whole table, MLB's seasons beside ours, one frame (both.py): of 100 runners, took the base (out at it), by outs, field, depth, launch, exit speed, direction, sprint speed, inning and score.   python3 -W ignore table.py [ARM]
from both import *
a=sys.argv[1] if len(sys.argv)>1 else 't1'; M=mlb(); O=ours(a)
def cell(x): return '%5.1f(%3.1f)%6d'%(100*x.took.mean(),100*x.out.mean(),len(x)) if len(x)>=30 else '    .     %6d'%len(x)
def row(t,g): print('%-26s'%t+' '.join('%-16s'%cell(x) for x in g))
for k in KN:
    m,o=M[M.kind==k],O[O.kind==k]; print('\n== %s: took it of 100 (out) runners; still at his base or held: the rest'%KN[k]); print('%-26s'%''+' '.join('%-16s'%x for x in ('all','no outs','one','two')))
    for y in (2024,2025,2026): q=m[m.y==y]; row('MLB %d'%y,[q]+[q[q.outs==i] for i in range(3)])
    row('ours',[o]+[o[o.outs==i] for i in range(3)]); fit,re=m[m.y<2026],m[m.y==2026]
    qs=m.far.quantile([0,.1,.25,.5,.75,.9,1]).values; vs=m.v.quantile([0,.1,.25,.5,.75,.9,1]).values; es=m.ev.quantile([0,.1,.25,.5,.75,.9,1]).values
    for t,c,b in (('field (LF CF RF)','pos',[6.5,7.5,8.5,9.5]),('feet out','far',qs),('launch','la',[-90,0,10,20,30,40,50,90]),('exit speed','ev',es),('direction','p',[-50,-30,-15,0,15,30,50]),('sprint speed','v',vs),('inning','inn',[0,3,6,8,30]),('batting side ahead by','diff',[-30,-3.5,-1.5,-.5,.5,1.5,3.5,30])):
        print('  %s: %s'%(t,' | '.join('%.4g to %.4g'%(b[i],b[i+1]) for i in range(len(b)-1))))
        for n,d in (('  MLB 2024, 2025',fit),('  MLB 2026',re),('  ours',o)): row(n,[d[(d[c]>b[i])&(d[c]<=b[i+1])] for i in range(len(b)-1)])
