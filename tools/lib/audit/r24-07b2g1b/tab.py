# 7b2g1b parts 1.2, 1.3 and 2.7: the place in front, MLB or ours, every table with 10 25 50 75 90.   python3 -I -W ignore tab.py mlb|mlb26|r2|a > out/tab-NAME.txt      (inches in front of the batter's body; gap: mph under that pitcher's own fastball)
import sys; sys.path.insert(0,'/home/user/Baseball3/tools/lib/audit/r24-07b2g1b'); from lib import *
n=sys.argv[1]; d=mlb() if n=='mlb' else mlb((2026,)) if n=='mlb26' else ours(n); d=d.assign(front=meets(d)) if n=='a' else d; M=n.startswith('mlb'); C=d[d.c>0]; print('#',n,len(d),'swings',len(C),'touched')
def row(l,x,least=300): print('  %-22s %s | n %6d'%(l,T(q5(x.front)),len(x))) if len(x)>=least else None
print('\n## touched balls by gap (all kinds), then each kind in the same step: middle')
for g in range(9): row(GL[g],C[C.g==g])
print('  %-10s'%'',' '.join('%9s'%x for x in GL))
for k in range(6): print('  %-10s'%KD[k],' '.join('%9.1f'%x.front.median() if len(x)>=300 else '        .' for x in (C[(C.k==k)&(C.g==g)] for g in range(9))),' | 10 to 90:',' '.join('%5.1f'%(x.front.quantile(.9)-x.front.quantile(.1)) if len(x)>=300 else '    .' for x in (C[(C.k==k)&(C.g==g)] for g in range(9))))
print('\n## by kind, touched');[row(KD[k],C[C.k==k]) for k in range(6)]
VB=[60,76,79,82,85,88,91,94,97,110]; print('\n## touched, middle: rows the pitch\'s speed, columns the gap; then missed'); 
for nm,X in (('touched',C),('missed',d[d.c==0])):
    for a,b in zip(VB,VB[1:]): print('  %-8s %3d-%3d'%(nm,a,b),' '.join('%9.1f'%x.front.median() if len(x)>=250 else '        .' for x in (X[(X.v>=a)&(X.v<b)&(X.g==g)] for g in range(9))))
print('\n## missed, foul, fair by gap')
for g in range(9):
    e=d[d.g==g]; print(' %s: of 100 swings missed %.1f, foul %.1f, fair %.1f'%(GL[g],*[100*(e.c==c).mean() for c in range(3)])); [row('    '+l,e[e.c==c],100) for c,l in enumerate(('missed','foul','fair'))]; row('    all',e)
    if not M: row('    foul past a line',e[e.r==2],100)
print('\n## by count, touched: near his fastball | 6.5 to 11.5 under | 11.5 up')
for b in range(4):
    for s in range(3):
        e=C[(C.balls==b)&(C.strikes==s)]; print('  %d-%d  '%(b,s),' | '.join('%s n %6d'%(T(q5(x.front)),len(x)) for x in (e[(e.g==1)],e[e.g.isin([4,5])],e[e.g>=6])))
print('\n## by times through the order (1 2 3 4), then by the pitch before in the at bat (none; within 1.5 of his fastball; 4 to 9 under; 9 up under), then the last two (both fast, both slow)')
G=(('near',[1]),('6.5-11.5',[4,5]),('11.5 up',[6,7,8])); FB=C.fb if M else C.fm; tt=C.n_thruorder_pitcher if M else C.seen+1; P1=C.p1 if M else C.p1.replace(0,np.nan); P2=C.p2 if M else C.p2.replace(0,np.nan); g1,g2=FB-P1,FB-P2
for l,gs in G:
    i=C.g.isin(gs); [row('%s, time %d'%(l,t),C[i&(tt==t)]) for t in (1,2,3,4)]
    row(l+', first pitch',C[i&P1.isna()]); row(l+', after near',C[i&(g1.abs()<1.5)]); row(l+', after 4-9',C[i&(g1>=4)&(g1<9)]); row(l+', after 9 up',C[i&(g1>=9)]); row(l+', two near',C[i&(g1.abs()<1.5)&(g2.abs()<1.5)]); row(l+', two 6.5 up',C[i&(g1>6.5)&(g2>6.5)])
print('\n## by height (feet) and by inside (feet toward the batter), touched')
for l,gs in G:
    e=C[C.g.isin(gs)]; [row('%s, z %.1f-%.1f'%(l,a,b),e[(e.z>=a)&(e.z<b)]) for a,b in ((0,1.6),(1.6,2),(2,2.4),(2.4,2.8),(2.8,3.2),(3.2,5))]; [row('%s, in %.1f %.1f'%(l,a,b),e[(e.ins>=a)&(e.ins<b)]) for a,b in ((-2,-.6),(-.6,-.3),(-.3,0),(0,.3),(.3,.6),(.6,2))]
s=C.share if M else C.assign(f=C.k<2).groupby(['yr','pitcher']).f.transform('mean')
if not M: s=d.assign(f=d.k<2).groupby(['yr','pitcher']).f.transform('mean')[C.index]
print('\n## by the pitcher\'s share of fastballs (four-seam and sinker)')
for l,gs in G: [row('%s, share %.2f-%.2f'%(l,a,b),C[C.g.isin(gs)&(s>=a)&(s<b)]) for a,b in ((0,.3),(.3,.4),(.4,.5),(.5,.6),(.6,1))]
print('\n## what each kind keeps once the gap (steps), height, inside and hand are held: middles, less four-seamers; touched; then with the pitch\'s speed in steps too')
SP=[30,76,79,82,85,88,91,94,97,120]; base=[C.ins.values,C.z.values,C.same.values*1.]
for l,co in (('as read',[]),('height, inside, hand',base),('and the gap',base+steps(C.gap,GB)),('and the speed, not the gap',base+steps(C.v,SP)),('gap and speed',base+steps(C.gap,GB)+steps(C.v,SP))):
    b,r=fit(C.front.values.astype(float),co); print('  %-28s'%l,T([np.median(r[(C.k==k).values])-np.median(r[(C.k==0).values]) for k in range(6)],'%+6.2f'),'| left over, sd %.2f'%r.std())
print('\n## misses, foul, fair of 100 swings by the place (inches), by gap: is it one curve?')
E=np.arange(0,72,6)
for g in (0,1,2,3,4,5,6,7,8):
    e=d[d.g==g]; h=[e[(e.front>=a)&(e.front<a+6)] for a in E]
    for c,l in enumerate(('missed','foul','fair')): print('  %-9s %-6s'%(GL[g],l),' '.join('%5.0f'%(100*(x.c==c).mean()) if len(x)>=150 else '    .' for x in h))
print('  places    ',' '.join('%5d'%a for a in E))
