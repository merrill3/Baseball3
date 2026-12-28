# 7b2g1 part 1, 1 to 4: where the bat points (ad, + the pull side) and how it climbs (aa) when it meets a ball, MLB beside ours: middle and 10 25 50 75 90 in every cell.   python3 -W ignore paper.py fair|foul|all "ARM .." "SEEDS" [2026]
from lib46 import *
kind,arms,seeds=sys.argv[1:4]; Y=(2026,) if '2026' in sys.argv else (2024,2025); f='/root/w/b.pkl' if kind=='fair' and not os.path.exists('/root/w/m46.pkl') else '/root/w/m46.pkl'
pick=dict(fair=lambda d:d[d.fair],foul=lambda d:d[~d.fair],all=lambda d:d)[kind]; F={'MLB':pick(real(Y,f))}
for a in arms.split(): F[a]=pick(ours(a,seeds)).dropna(subset=['ad','aa','la'])
cnt=lambda d:np.select([(d.s==2),(d.b>d.s),(d.b==d.s)],[3,0,1],2)
for d in F.values(): d['cn']=cnt(d); d['all']=0
CUT=[('kind','k',range(6),KD),('speed, fastballs (four-seam, sinker)','v0',[(0,90),(90,92),(92,94),(94,96),(96,98),(98,110)],None),('speed, slow (slider, curve, change)','v1',[(0,76),(76,80),(80,84),(84,87),(87,90),(90,100)],None),('across, feet toward the batter','ins',[(-2,-.6),(-.6,-.3),(-.3,0),(0,.3),(.3,.6),(.6,2)],None),('up and down, feet','z',[(0,1.6),(1.6,2),(2,2.4),(2.4,2.8),(2.8,3.2),(3.2,5)],None),('count','cn',range(4),['ahead','even','behind','two strikes']),('hand','same',[True,False],['same','other'])]
for c,nm in (('ad','WHERE THE BAT POINTS'),('aa','HOW IT CLIMBS')):
    for R in (True,False):
        D={n:S(d,R) for n,d in F.items()}; print('\n## %s, %s, %s-handed, MLB %s | mean, sd, 10 25 50 75 90, share'%(nm,kind,'right' if R else 'left',Y)); tell=lambda l,m,n,N:print('   %-22s %-6s %6.1f %5.1f |%s | %.3f'%(l,n,m[c].mean(),m[c].std(),T(q5(m[c])),len(m)/N))
        for n,d in D.items(): tell('all',d,n,len(d))
        for t,col,cells,names in CUT:
            print('  '+t)
            for i,x in enumerate(cells):
                for n,d in D.items():
                    if col[0]=='v': e=d[d.k.isin([0,1] if col=='v0' else [3,4,5])&(d.release_speed>=x[0])&(d.release_speed<x[1])]
                    elif isinstance(x,tuple): e=d[(d[col]>=x[0])&(d[col]<x[1])]
                    else: e=d[d[col]==x]
                    tell(names[i] if names else '%g to %g'%x,e,n,len(d))
if kind=='fair':
    LB=[-60,-30,-10,0,10,14,18,22,26,30,35,40,60]; PB=[-45,-30,-15,0,15,30,45]
    print('\n## the climb by launch, all speeds and 88 mph up: middle, 10 to 90, 10 25 50 75 90')
    for ev in (0,88):
        for a,b in zip(LB,LB[1:]):
            for n,d in F.items(): e=d[(d.la>=a)&(d.la<b)&(d.ev>=ev)]; q=q5(e.aa); print('   %3d up, %3d to %3d %-6s %5.1f span %5.1f |%s | %d'%(ev,a,b,n,q[2],q[4]-q[0],T(q),len(e)))
    print('\n## the climb by where it landed (middle; 10 to 90), 88 mph up, by launch; from the left: opposite line')
    for a,b in ((-90,0),(0,10),(10,14),(14,18),(18,22),(22,26),(26,30),(30,35),(35,40)):
        for n,d in F.items():
            e=d[(d.la>=a)&(d.la<b)&(d.ev>=88)]; r=[q5(e[(e.p>=x)&(e.p<y)].aa) for x,y in zip(np.arange(-45,45,10),np.arange(-35,46,10))]; print('   %3d to %3d %-6s %s | rise %.1f | spans %s'%(a,b,n,T([x[2] for x in r]),r[-1][2]-r[0][2],T([x[4]-x[0] for x in r])))
print('\n## the two together: the climb\'s slope on the direction and what is left, by kind; the same on the place in front; and the climb on direction among balls met at the same place in front')
for n,d in F.items():
    for R in (True,False):
        o=[]
        for k in [None]+list(range(6)):
            e=S(d,R) if k is None else S(d,R)[lambda z:z.k==k]; b=np.polyfit(e.ad,e.aa,1); s=(e.aa-np.polyval(b,e.ad)).std(); g=np.polyfit(e.front,e.ad,1); h=np.polyfit(e.front,e.aa,1); A=e.ad-np.polyval(g,e.front); C=e.aa-np.polyval(h,e.front); o.append('%s: climb on dir %.2f left %.1f; dir on front %.2f left %.1f; climb on front %.2f left %.1f; rests tied %.2f'%('all' if k is None else KD[k],b[0],s,g[0],A.std(),h[0],C.std(),np.corrcoef(A,C)[0,1] if A.std()>.1 else np.nan))
        print('   %-6s %s '%(n,'RL'[not R])+'\n            '.join(o))
print('\n## hitter to hitter (true, by split halves) and swing to swing, SD in degrees; hitters with 100 balls up; with the kind, place and speed taken out as well')
for n,d in F.items():
    d['zb']=(d.z//.5).clip(1,8); d['xb']=(d.ins//.4).clip(-4,4); d['vb']=(d.release_speed//3); 
    for c in ('ad','aa','front'):
        for R in (True,False): a=split(S(d,R),c,least=100); b=split(S(d,R),c,('k','zb','xb','vb','cn'),least=100); print('   %-6s %-5s %s hitters %.2f, swings %.2f | with the pitch taken out %.2f, %.2f | %d'%(n,c,'RL'[not R],*a[:2],*b[:2],a[2]))
print('\n## few swings against regulars: balls a hitter-season under 60, 60 to 200, 200 to 350, more: fastballs\' mean and sd, slow pitches\'; climb')
for n,d in F.items():
    N=d.groupby(['batter','y']).ad.transform('size')*(1 if n!='MLB' or kind=='fair' else 1)
    for a,b in ((0,60),(60,200),(200,350),(350,9999)):
        e=d[(N>=a)&(N<b)]; g=e[e.k<2]; h=e[e.k>2]; print('   %-6s %4d up share %.3f | fast ad %.1f (%.1f) aa %.1f (%.1f) | slow ad %.1f (%.1f) aa %.1f (%.1f) | front fast %.1f slow %.1f'%(n,a,len(e)/len(d),g.ad.mean(),g.ad.std(),g.aa.mean(),g.aa.std(),h.ad.mean(),h.ad.std(),h.aa.mean(),h.aa.std(),g.front.mean(),h.front.mean()))
