# 7b2f15 (677), part 3: who ended with the ball (675's table: MLB and hb3 on MLB's mix from 667's printed rows; an arm is hb3 moved by the arm less hb3 as they fall), errors, double plays, the clean clock, the misplay itself.   python3 -I -W ignore who15.py hb3 shut t1a ..
import sys,re; sys.path.insert(0,'.'); exec(open('read15.py').read()); O={a:prep(ours(a)) for a in ['hb3']+[a for a in sys.argv[1:] if a!='hb3']}; T={}; NL=154172
for l in open('../r24-07b2f13/out/ways12-hb3.txt'):
    m=re.match(r'  (<75|75-85|85-95|95-105|105\+|all)\s+[\d.]+ \|\s+([\d.]+)\s+([\d.]+)\s+([\d.]+) \|\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+) \|',l)
    if m and m[1] not in T: T[m[1]]=np.array([float(x) for x in m.groups()[1:]])
E5=(('<75',0,75),('75-85',75,85),('85-95',85,95),('95-105',95,105),('105+',105,200)); inn=lambda o:o.man<7
def w3(o,q): return 1000*np.array([(inn(o)&~o.hit&q).mean(),(inn(o)&o.hit&q).mean(),(~inn(o)&q).mean()])
print('who ended with it, of 1,000 low balls, less MLB (error): out, hit, through')
for a,o in O.items():
    S=np.zeros(3)
    for n,lo,hi in E5+(('all',0,200),):
        m=T[n][:3]; h=np.array([T[n][3],T[n][4]+T[n][5],T[n][6]]); q=(o.ev>=lo)&(o.ev<hi); H=O['hb3']; q0=(H.ev>=lo)&(H.ev<hi); x,x0=w3(o,q),w3(H,q0); c=x*x0.sum()/x.sum()-x0; y=h+c*h.sum()/x0.sum(); er=1000*np.sqrt(x/1000*(1-x/1000)/len(o)+m/1000*(1-m/1000)/NL)
        if n!='all': S+=y-m
        print('  %-5s %-6s MLB %6.1f %5.1f %5.1f | %+5.1f %+5.1f %+5.1f (%.1f %.1f %.1f)'%(a,n,*m,*(y-m),*er)+('' if n!='all' else ' | sum of the speeds %+.1f %+.1f %+.1f | by season, as they fall less hb3: '%tuple(S)+' ; '.join('%+.1f %+.1f %+.1f'%tuple(w3(o,o.y==s)*len(o)/(o.y==s).sum()-w3(H,H.y==s)*len(H)/(H.y==s).sum()) for s in SEEDS)))
M=mlb(); M=prep(M[M.man.between(1,6)]); print('\nerrors of 1,000 low balls (MLB: first touched by an infielder, over %d low balls)'%NL); tot=1000*M.err.sum()/NL; print('  MLB    %.1f | P %.1f 1B %.1f 2B %.1f 3B %.1f SS %.1f (as the balls fall)'%(tot,*(1000*(M.err&(M.man==p)).sum()/NL for p in (1,3,4,5,6))))
for a,o in O.items(): print('  %-5s  %.1f | '%(a,1000*(o.err&inn(o)).mean())+' '.join('%s %.1f'%(n,1000*(o.err&(o.man==p)).mean()) for p,n in ((1,'P'),(3,'1B'),(4,'2B'),(5,'3B'),(6,'SS')))+' | wild throws %.1f | by season %s'%(1000*(o.err&(o.k==3)&(o.g==1)&(o.lost==0)).mean(),' '.join('%.1f'%(1000*(o.err&inn(o))[o.y==s].mean()) for s in SEEDS)))
print('\ndouble plays: chances (first taken, under two out, a low ball an infielder had), turned of 100 (error), by season | of them: no misplay, turned; a misplay, of 100 chances and turned')
for a,o in O.items():
    c=inn(o)&(o.bases.astype(int)%2==1)&(o.outs<2)&(o.g+(o.k==1)+(o.k==3)>0); d=o.code==5; l=o.lost>0; print('  %-5s %d | %.1f (%.1f) | %s | %.1f | %.1f %.1f'%(a,c.sum(),100*d[c].mean(),100*np.sqrt(d[c].mean()*(1-d[c].mean())/c.sum()),' '.join('%.1f'%(100*d[c&(o.y==s)].mean()) for s in SEEDS),100*d[c&~l].mean(),100*l[c].mean(),100*d[c&l].mean() if (c&l).any() else 0))
print('\nthe clean clock (no misplay): plays to first; seconds from stop to release; margin at first; 10 50 90')
for a,o in O.items():
    p=inn(o)&(o.k==2)&(o.base==1)&(o.lost==0); rel=o.up+o.ran+o.xfer-o.hurry-o.T0; got=np.where(o.dive==1,'dive',np.where(o.feet<8,'set','run'))
    for g in ('set','run','dive'):
        for n,h in (('hard',o.hard),('soft',~o.hard)): s=p&(got==g)&h; print('  %-5s %-4s %s %5.1f of 100 | %s | %s'%(a,g,n,100*s.sum()/p.sum(),pct(rel[s&(o.carry==0)]),pct((o.tb-o.t1)[s])))
    l=(o.lost>0)&inn(o); r=inn(o)&(o.g==1)
    if l.any():
        print('  %s misplays of 100 balls picked up: hard %.1f soft %.1f; set %.1f run %.1f dive %.1f; seconds 10 50 90 %s'%(a,*(100*l[r&q].mean() for q in (o.hard,~o.hard,got=='set',got=='run',got=='dive')),pct(o.lost[l])))
        print('     what came of them, of 1,000 low balls: %.1f: hit %.1f, error %.1f, somebody out %.1f; by the seconds lost, out of 100: %s'%tuple([1000*l.mean()]+[1000*(l&x).mean() for x in (o.hit,o.err,~o.hit&~o.err)]+[' '.join('%s %.0f'%(n,100*(~o.hit&~o.err)[l&(o.lost>=x)&(o.lost<z)].mean()) for n,x,z in (('<.5',0,.5),('.5-1',.5,1),('1-1.5',1,1.5),('1.5-2.5',1.5,2.5),('2.5+',2.5,99)))]))
