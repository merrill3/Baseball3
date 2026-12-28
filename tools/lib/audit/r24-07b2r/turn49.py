# 7b2r, 549b: is the tag-up's lost time the outfielder's turn? The fit of tagfit.py (how much our clock favors the arm) split by the angle between his run to the catch and the throw, by coming in or going back, by feet run, and by what else might go with it; then with 548's ramp put on catches.   python3 -W ignore turn49.py
#   One pooled fit gives the spread, the ask, and never; each cell then has a clock of its own (golden search), error from the curve of its likelihood. The man's start is his average place in ours (by field and the batter's side; MLB's, 544), for MLB's plays and for ours alike; ours with his true start is the test of that.
from tagfit import *
def gold(f,a=-1.2,b=1.6):
    g=.618034; c,d=b-g*(b-a),a+g*(b-a); fc,fd=f(c),f(d)
    for _ in range(26):
        if fc<fd: b,d,fd=d,c,fc; c=b-g*(b-a); fc=f(c)
        else: a,c,fc=c,d,fd; d=a+g*(b-a); fd=f(d)
    return (a+b)/2
def clk(x,p):
    C=cells(x); f=lambda d:nll([d,*p[1:]],C); d=gold(f); h=.04; k=(f(d+h)-2*f(d)+f(d-h))/h/h; return d,1/np.sqrt(max(k,1e-6))
S=O.assign(L1=O.L.gt(0)*1) if False else O
D=runs(); D=D[(D.pos>=7)&~D.park.isin(OUT)]; SP=D.drop_duplicates(['seed','play']).groupby(['pos','L'])[['sx','sy']].mean()   # his average place, by field and batter's side (L 1 left)
def turn(d,x,y,sx,sy,L):
    b=np.where((d.kind=='f3h').values[:,None],np.array([[0,0]]),np.array([[-63.64,63.64]])); gx,gy=x-sx,y-sy; hx,hy=b[:,0]-x,b[:,1]-y; r=np.hypot(gx,gy); return np.degrees(np.arccos(np.clip((gx*hx+gy*hy)/np.maximum(r*np.hypot(hx,hy),1e-6),-1,1))),r,np.hypot(sx,sy)-np.hypot(x,y)
def add(d,mlb):
    d=d.copy(); a=np.radians(d.p) if mlb else None; x=(d.far*np.sin(a)).values if mlb else d.px.values; y=(d.far*np.cos(a)).values if mlb else d.py.values; lh=(d.stand=='L').astype(int).values if mlb else O_L.loc[d.index].values
    q=SP.reindex(list(zip(d.pos.values,lh))).values; d['A'],d['ran'],d['came']=turn(d,x,y,q[:,0],q[:,1],0)
    if not mlb: d['A0'],d['ran0'],_=turn(d,x,y,d.sx.values,d.sy.values,0)
    return d
raw=ours(); O_L=raw.loc[O.index,'L'].astype(int)
MM,OO=add(M,1),add(O,0); share=lambda a:np.clip((a-30)/90,0,1)
E=[0,30,60,90,120,181]
if __name__=='__main__':
    print('MLB\'s catches by an outfielder, launch to 50 degrees. In each cell: plays | our clock favors the arm by (error), seconds. 2024 and 2025 | 2026 | six seasons || ours in the seasons (0 is right), the start as averaged')
    for k in ('f3h','f2t'):
        m,o=MM[(MM.kind==k)&(MM.la<=50)],OO[(OO.kind==k)&(OO.sk==6)]; Y=[('24-25',m[m.y.isin([2024,2025])]),('2026',m[m.y==2026]),('six',m),('ours',o)]; P0={n:best(cells(x))[0] for n,x in Y}
        print('\n== %s: pooled: '%KN[k]+' | '.join('%s %+.2f, asks %+.2f'%(n,p[0],p[3]) for n,p in P0.items())); print('  the angle, 10 25 50 75 90: MLB %s | ours, start averaged %s | ours, true start %s'%(pc(m.A,'%4.0f'),pc(o.A,'%4.0f'),pc(o.A0,'%4.0f'))); print('  true angle of ours by the averaged angle\'s step (middle): '+' '.join('%.0f'%x.A0.median() for _,x in o.groupby(pd.cut(o.A,E))))
        def row(t,f):
            c=[]
            for n,x in Y: x=x[f(x)]; c.append('%5d %+.2f (%.2f)'%(len(x),*clk(x,P0[n])) if len(x)>=60 else '%5d   .        '%len(x))
            print('  %-34s '%t+' | '.join(c[:3])+' || '+c[3])
        for a,b in zip(E[:-1],E[1:]): row('angle %d to %d'%(a,b),lambda x:x.A.between(a,b,inclusive='left'))
        for a,b in zip(E[:-1],E[1:]): row('ran 30 ft up, angle %d to %d'%(a,b),lambda x:x.A.between(a,b,inclusive='left')&(x.ran>=30))
        row('came in 15 ft up',lambda x:x.came>15); row('within 15 ft in or out',lambda x:x.came.abs()<=15); row('went back 15 to 40',lambda x:x.came.between(-40,-15.001)); row('went back 40 up',lambda x:x.came<-40)
        for a,b in ((0,15),(15,30),(30,45),(45,60),(60,80),(80,200)): row('ran %d to %d ft'%(a,b),lambda x:x.ran.between(a,b,inclusive='left'))
        for a,b in ((0,230),(230,260),(260,290),(290,320),(320,480)): row('throw %d to %d ft'%(a,b),lambda x:x.L.between(a,b,inclusive='left'))
        for q,t in ((7,'left'),(8,'center'),(9,'right')): row(t+' field',lambda x:x.pos==q)
        for a,b in ((0,84),(84,88),(88,92),(92,120)): row('his arm %d to %d'%(a,b),lambda x:x.arm.between(a,b,inclusive='left'))
        for a,b in ((0,26),(26,27),(27,28),(28,29),(29,40)): row('runner %d to %d ft/s'%(a,b),lambda x:x.v.between(a,b,inclusive='left'))
        for a,b in ((-90,20),(20,30),(30,40),(40,50.01)): row('launch %d to %d'%(a,b),lambda x:x.la.between(a,b,inclusive='left'))
        print('  the ramp (30 to 120 degrees) on catches, height h: log likelihood against none, and the clock left')
        for n,x in Y[:3]: 
            b0=best(cells(x))[1]; print('    %-6s '%n+' | '.join('h %.2f: %+.1f, %+.2f'%(h,b0-l,p[0]) for h in (-.25,.25,.5,.75) for p,l in [best(cells(x.assign(m=x.m+h*share(x.A))))]))
        print('  with the ramp of .5 s, what is left by step (24-25 | 2026 | six): ',end=''); Q=[(n,x.assign(m=x.m+.5*share(x.A))) for n,x in Y[:3]]; R=[best(cells(x))[0] for _,x in Q]
        print(' ; '.join('%d to %d: '%(a,b)+' | '.join('%+.2f (%.2f)'%clk(x[x.A.between(a,b,inclusive='left')],p) if x.A.between(a,b,inclusive='left').sum()>=60 else '.' for (_,x),p in zip(Q,R)) for a,b in zip(E[:-1],E[1:])))
