# 7b2f14 (675), part 1: ours on MLB's table.   python3 -I -W ignore part1.py ARM
import sys; sys.path.insert(0,'.'); exec(open('read14.py').read()); A=sys.argv[1]; o=ours(A); N=len(o)
print('%s: %d low balls (seasons %s); first touched by an infielder %d, of 1,000 %.1f (MLB %.1f); got by a glove counted as touched %.1f'%(A,N,' '.join(str((o.s==s).sum()) for s in SEEDS),(o.man>0).sum(),1000*(o.man>0).mean(),1000*M['all'][0]/NLOW,1000*(o.manb>0).mean()))
print('of 1,000 low balls: hits an infielder had %.1f (door %.1f, knocked down %.1f, other %.1f); hits with a glove passed first and an outfielder ending with it %.1f; through %.1f; errors %.1f'%tuple(1000*x.mean() for x in (o.hit&(o.man>0),o.hit&o.door,o.hit&o.knock&(o.man>0),o.hit&(o.man>0)&~o.door&~o.knock,o.hit&(o.man==0)&(o.past>=0),o.man==0,o.err&(o.man>0))))
print('by season: hits an infielder had '+' '.join('%.1f'%(1000*(o.hit&(o.man>0))[o.s==s].mean()) for s in SEEDS)+'; through '+' '.join('%.1f'%(1000*(o.man==0)[o.s==s].mean()) for s in SEEDS))
q=lambda t:[100*(t&(o.sp==s)).sum()/t.sum() for s in ('slow','mid','fast')]
for n,t,k in (('not a chop, all speeds',(o.man>0)&(o.ls!='chop'),['%s, %%s'%e for e in ('u75','75','85','95','105')]),('hard chops',sel(o,'hard chop'),['hard chop, %s'])):
    m=np.array([sum(M[a%s][0] for a in k) for s in ('slow','mid','fast')]); print('runners slow, middle, fast of 100 balls, %s: MLB %s | ours %s'%(n,' '.join('%.1f'%x for x in 100*m/m.sum()),' '.join('%.1f'%x for x in q(t))))
print('runner\'s ft/s of ours on these balls, 10 50 90: '+pct(o.v[o.man>0]))
print('\nrow | balls of 1,000 low balls, MLB ours | of 100: hits MLB, ours, less (error) [without the door] {glove passed counted} | errors MLB, ours, less (error) | both, less | hits of 1,000 low balls: MLB, ours; less: by the rate (error), by our share of balls | less of 100 by season')
def row(n):
    c,h,e=M[n]; s=sel(o,n); k=s.sum(); b=sel(o,n,'manb')
    if k<30: print('  %-32s ours too few (%d)'%(n,k)); return
    y=100*o.hit[s].mean(); z=100*o.err[s].mean(); y0=100*(o.hit&~o.door)[s].sum()/max(1,(s&~o.door).sum()); eh=np.hypot(se(h,c),se(y,k)); ee=np.hypot(se(e,c),se(z,k)); w=c/NLOW; u=k/N
    print('  %-32s %5.1f %5.1f | %5.1f %5.1f %+5.1f (%.1f)%s [%4.1f] {%4.1f} | %4.1f %4.1f %+4.1f (%.1f) | %+5.1f | %5.2f %5.2f ; %+5.2f (%.2f) %+5.2f | %s'%(n,1000*w,1000*u,h,y,y-h,eh,'*' if abs(y-h)>3*eh else ' ',y0,100*o.hit[b].mean(),e,z,z-e,ee,y+z-h-e,10*w*h,10*u*y,10*w*(y-h),10*w*eh,10*(u-w)*y,' '.join('%+.1f'%(100*o.hit[s&(o.s==q)].mean()-h) for q in SEEDS)))
T=[('BY EXIT SPEED',['all','u75','75','85','95','105']),('BY LAUNCH',['%s %s'%(a,b) for a in ('hard','soft') for b in ('chop','down','flat','liner')]),('HARD, BY LAUNCH AND RUNNER',['hard %s, %s'%(b,s) for b in ('chop','down','flat','liner') for s in ('slow','mid','fast')]),
 ('NOT A CHOP, BY SPEED AND RUNNER',['%s, %s'%(e,s) for e in ('u75','75','85','95','105') for s in ('slow','mid','fast')]),('BY THE MAN (1 pitcher 2 catcher 3 first 4 second 5 third 6 short)',['man %d, %s'%(p,x) for p in (1,3,4,5,6) for x in ('all','under 85','85 up, not a chop','85 up, not a chop, slow runner')]+['man 2, all']),('BY MAN AND LAUNCH',['man %d %s %s'%(p,h,l) for p in (5,6,4,3) for h in ('hard','soft') for l in ('chop','down','flat','liner')])]
for t,r in T: print(t); [row(n) for n in r]
print('RACE: fast less slow, hits of 100, not a chop: MLB; ours, less (error) [without the door]')
for e in ('u75','75','85','95','105'):
    f,s=M[e+', fast'],M[e+', slow']; F,S=sel(o,e+', fast'),sel(o,e+', slow'); g=lambda d:100*((o.hit&d)[F].sum()/(F&d).sum()-(o.hit&d)[S].sum()/(S&d).sum()); v=g(o.hit|True); er=np.sqrt(se(f[1],f[0])**2+se(s[1],s[0])**2+se(100*o.hit[F].mean(),F.sum())**2+se(100*o.hit[S].mean(),S.sum())**2)
    print('  %-4s MLB %+4.1f ours %+4.1f, %+4.1f (%.1f) [%+4.1f]'%(e,f[1]-s[1],v,v-f[1]+s[1],er,g(~o.door)))
