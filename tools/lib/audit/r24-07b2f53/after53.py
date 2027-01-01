# 7b2f53 (721): written AFTER the fit was seen: is the fit the only one; the misfit with lean and wait held inside the brief's ranges; the brake's worth; the speed slope the race would have; what cancels inside the pins.   python3 -I -W ignore after53.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.argv=['x','none']; exec(open(os.path.dirname(os.path.abspath(__file__))+'/part2.py').read()); import itertools
proof46(A); m=runners(low(mlb53()),['v']); say=out('after.txt'); T=lambda *a:say(*a,top=True); pp=Paper(); r0=pp.rows((0,0,0)); pins=np.array([21.1,15.2,-13.3]); y=m.db.values*1.; OB=[[sel(m,b,**k) for b,k in c] for c in PC]; pins=100*np.array([y.mean()]+[y[a].mean()-y[b].mean() for a,b in OB[1:]]); E2=np.array([1.6,8.1,4.2])
val,_=fit(pp,r0,pins,E2,(-1,.2,.5),(-2.5,-1.5,-1.5),(2,3,4)); S=[]
for z in itertools.product((-1.8,-1.4,-1,-.5),(-.9,-.3,.3,.9),(-.4,.2,.8,1.6)):
    f=least_squares(lambda x:(val(x)-pins)/E2,z,bounds=((-2.5,-1.5,-1.5),(2,3,4)),diff_step=.01,x_scale=(.1,.1,.3))
    if 2*f.cost<1: S.append(tuple(np.round(f.x,2))+(round(2*f.cost,2),))
T('answers with a misfit under 1, from 64 starts (gap, lean, wait, misfit):'); K=[]
for s in sorted(S):
    if not any(max(abs(s[i]-k[i]) for i in range(3))<.06 for k in K): K.append(s); T('  ',s,'found',sum(max(abs(s[i]-q[i]) for i in range(3))<.06 for q in S),'times')
T('lean held, gap and wait fitted: misfit')
for l in (-.8,-.4,0,.2,.4,.6):
    b=min((least_squares(lambda x:(val((x[0],l,x[1]))-pins)/E2,(g,w),bounds=((-2.5,0),(2,1.5)),diff_step=.01,x_scale=(.1,.3)) for g in (-1.5,-1,-.5) for w in (.3,1)),key=lambda f:f.cost); T('  lean %+.1f: gap %+.2f, wait %.2f, misfit %.1f, pins %s'%(l,b.x[0],b.x[1],2*b.cost,np.round(val((b.x[0],l,b.x[1])),1)))
d=(pp.w1-pp.w0); T('the brake the code keeps for a leaning runner is worth, s: '+', '.join('base %d %.2f'%(k+1,np.median(d[pp.run[:,k],k])) for k in range(3))+'; way back without it: '+', '.join('%.2f'%np.median(pp.w0[pp.run[:,k],k]) for k in range(3)))
r=pp.rows((-1.51,-.77,.47)); z=r[sel(r,2,f=False,who=CORN)]; u=z.v-z.v.mean(); T('speed, a ft/s more: paper, corner catches, first empty %+.2f'%(100*(u*z.p).sum()/(u*u).sum())+'; paper, middle, first taken %+.2f'%(lambda z:100*((z.v-z.v.mean())*z.p).sum()/((z.v-z.v.mean())**2).sum())(r[sel(r,2,f=True,who=MID)])+'; spread of our runners\' speed %.1f ft/s'%z.v.std())
T('INSIDE THE LEVEL PIN: of 100 runners, paper for MLB, and each base\'s share of the runners')
for b in (1,2,3): a,c=r[r.b==b],m[m.b==b]; T('  base %d: %.1f for %.1f (%.1f); share %.0f, %.0f'%(b,100*a.p.mean(),*sh(c)[:2],100*len(a)/len(r),100*len(c)/len(m)))
T('INSIDE THE GAPS: '+'; '.join('%s %.1f for %.1f'%(n,100*r.p[sel(r,2,**k)].mean(),100*m.db[sel(m,2,**k)].mean()) for n,k in (('middle, under 10, taken',PC[1][0][1]),('empty',PC[1][1][1]),('first empty, corner',PC[2][0][1]),('middle',PC[2][1][1]))))
