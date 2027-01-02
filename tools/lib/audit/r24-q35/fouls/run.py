import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v35/fouls')
from lib import *
parts=sys.argv[1] if len(sys.argv)>1 else 'ABCD'
a=load('bip'); b=load('foul'); T=pd.concat([a,b],ignore_index=True)
print('fair %d, fouls %d (files %d, %s to %s)'%(len(a),len(b),b.file.nunique(),b.file.min(),b.file.max()))
def row6(q,lab):
    print('  %-9s'%lab,' | '.join('%4.1f(%.1f)%6d'%(100*csh(q.hard[q.b==j],q.who[q.b==j])[0],100*csh(q.hard[q.b==j],q.who[q.b==j])[1],(q.b==j).sum()) for j in range(6)))
if 'A' in parts:
    print('\n== A0 missing, fouls'); n=len(b)
    print(' no speed %.1f | no launch %.1f | no bat tracking %.1f | with speed, no bat tracking %.1f | with bat tracking, no speed %.1f'%(100*b.ev.isna().mean(),100*b.la.isna().mean(),100*(~b.bt).mean(),100*(~b.bt)[b.trk].mean(),100*(~b.trk)[b.bt].mean()))
    for y in (2024,2025,2026): q=b[b.y==y]; print('  %d n=%d no speed %.1f no bat tracking %.1f'%(y,len(q),100*(~q.trk).mean(),100*(~q.bt).mean()))
    print(' no speed by band (fouls with depth): ',' | '.join('%.1f n=%d'%(100*(~b.trk)[b.b==j].mean(),(b.b==j).sum()) for j in range(6)))
    print(' hard share, fouls with speed: banded',f(b.hard[b.trk&b.bt],b.who[b.trk&b.bt]),'| not banded',f(b.hard[b.trk&~b.bt],b.who[b.trk&~b.bt]))
    print(' fair: no speed %.2f, no bat tracking %.1f; hard share banded'%(100*(~a.trk).mean(),100*(~a.bt).mean()),f(a.hard[a.trk&a.bt],a.who[a.trk&a.bt]),'| not banded',f(a.hard[a.trk&~a.bt],a.who[a.trk&~a.bt]))
    U=T[T.trk&T.bt].reset_index(drop=True)
    print('\n== A1 share 95 up by band (deepest first): share(err) n')
    for lo,hi,nm in LG+((-99,99,'all'),):
        q=U[(U.la>=lo)&(U.la<hi)]; print(' launch',nm); row6(q[q.fair],'fair'); row6(q[~q.fair],'foul'); row6(q,'both')
        print('  %-9s'%'foul/100',' | '.join('%4.1f'%(100*(~q.fair)[q.b==j].mean()) for j in range(6)))
    print('\n== A2 band 6: fair, foul, both, rise (both-fair), and band 6 less band 4 fair -> both; errors by batter bootstrap')
    def st(q):
        s=lambda m: q.hard[m].mean() if m.any() else np.nan
        f6,o6,b6=s(q.fair&(q.b==5)),s(~q.fair&(q.b==5)),s(q.b==5); f4,b4=s(q.fair&(q.b==3)),s(q.b==3)
        return 100*np.array([f6,o6,b6,b6-f6,o6-f6,f6-f4,b6-b4,(b6-b4)-(f6-f4)])
    for lo,hi,nm in LG+((-99,99,'all'),):
        q0=U[(U.la>=lo)&(U.la<hi)&U.b.isin([3,5])]
        for lab,q in [('all',q0)]+[(str(y),q0[q0.y==y]) for y in (2024,2025,2026)]+[('R',q0[q0.R]),('L',q0[~q0.R])]:
            v=st(q); e=boot(st,q,150 if lab=='all' else 60); print('  %-8s %-4s'%(nm,lab),'fair %.1f(%.1f) foul %.1f(%.1f) both %.1f(%.1f) | rise %+.1f(%.1f) | foul-fair %+.1f(%.1f) | 6-4 fair %+.1f(%.1f) both %+.1f(%.1f) change %+.1f(%.1f)'%tuple(x for p in zip(v,e) for x in p),'n6 fair %d foul %d'%((q.fair&(q.b==5)).sum(),(~q.fair&(q.b==5)).sum()))
    print('\n== A3 held cells (737 held): band effects vs band 4, fair only | both; last = band 6 change, bootstrap error')
    for lo,hi,nm in LG[:2]:
        q0=U[(U.la>=lo)&(U.la<hi)].copy(); q0['h']=100*q0.hard
        for tn in (False,True):
            fn=lambda q: np.concatenate([held(q[q.fair],'h',tn),held(q,'h',tn)]); v=fn(q0); e=boot(fn,q0,60)
            d6=lambda q: np.array([held(q,'h',tn)[5]-held(q[q.fair],'h',tn)[5]]); e6=boot(d6,q0,60)
            print('  %-8s %-14s fair:'%(nm,'speeds+turn' if tn else 'speeds'),' '.join('%+.1f(%.1f)'%(x,y) for x,y in zip(v[:6],e[:6])),'| both:',' '.join('%+.1f(%.1f)'%(x,y) for x,y in zip(v[6:],e[6:])),'| band 6 change %+.1f(%.1f)'%(v[11]-v[5],e6[0]))
    print('\n== A4 bounds, band 6 both-share by launch: measured | untracked-speed fouls all soft | half rate | twice | all hard (untracked given the tracked launch mix of band 6)')
    n6u=((b.b==5)&~b.trk).sum(); q6=U[U.b==5]; nf6=(~q6.fair).sum()
    for lo,hi,nm in LG+((-99,99,'all'),):
        q=q6[(q6.la>=lo)&(q6.la<hi)]; fo=q[~q.fair]; add=n6u*len(fo)/max(nf6,1); h,n=q.hard.sum(),len(q); r=fo.hard.mean(); fa=q[q.fair].hard.mean()
        print('  %-8s fair %.1f | measured %.1f | soft %.1f | half %.1f | twice %.1f | hard %.1f   (untracked band-6 fouls %d, share here %.0f)'%(nm,100*fa,100*h/n,100*h/(n+add),100*(h+.5*r*add)/(n+add),100*(h+min(2*r,1)*add)/(n+add),100*(h+add)/(n+add),n6u,add))
DB=[-99,-20,-15,-10,-5,0,5,10,15,20,25,30,99]; DC=[-99,-10,0,10,20,30,99]; TB=[0,10,20,30,40,99]
def slope(q,x,fe): # within-fe slope of foul on x, batter-clustered sandwich
    k=pd.factorize(fe)[0]; xv=q[x].values-pd.Series(q[x].values).groupby(k).transform('mean').values; yv=(~q.fair).values*1.; yv=yv-pd.Series(yv).groupby(k).transform('mean').values
    be=(xv*yv).sum()/(xv*xv).sum(); e=yv-be*xv; u,i=np.unique(q.who.values,return_inverse=True); se=np.sqrt((np.bincount(i,xv*e)**2).sum())/(xv*xv).sum(); return 100*be,100*se
def twoway(H,lab):
    fo=(~H.fair)*1.; print('\n--',lab,'n=%d fouls %d, foul share'%(len(H),fo.sum()),f(fo,H.who))
    for side,q in (('both',H),('R',H[H.R]),('L',H[~H.R])):
        c=pd.cut(q['dir'],DB); print('  dir(pull+) %-4s'%side,' | '.join('%s %.0f(%.0f)%d'%(str(k.right if k.right<99 else '30+'),100*csh((~s.fair)*1.,s.who)[0],100*csh((~s.fair)*1.,s.who)[1],len(s)) for k,s in q.groupby(c,observed=True)))
    for y in (2024,2025,2026): q=H[H.y==y]; c=pd.cut(q['dir'],DC); print('  dir coarse %d'%y,' | '.join('%.0f(%.0f)%d'%(100*csh((~s.fair)*1.,s.who)[0],100*csh((~s.fair)*1.,s.who)[1],len(s)) for k,s in q.groupby(c,observed=True)))
    c=pd.cut(H.turn.abs(),TB,right=False); print('  |turn| 0-10,10-20,20-30,30-40,40+:',' | '.join('%.0f(%.0f)%d'%(100*csh((~s.fair)*1.,s.who)[0],100*csh((~s.fair)*1.,s.who)[1],len(s)) for k,s in H.groupby(c,observed=True)),'| share of turn>0: %.1f'%(100*(H.turn>0).mean()))
    print('  two-way rows dir (<-10,-10..0,0..10,10..20,20..30,30+) x |turn| cols: share(n)')
    d2=pd.cut(H['dir'],DC)
    for k,s in H.groupby(d2,observed=True):
        c=pd.cut(s.turn.abs(),TB,right=False); g=s.groupby(c,observed=False); print('   %-14s'%str(k),' | '.join('%3.0f(%d)'%(100*(~x.fair).mean() if len(x) else np.nan,len(x)) for _,x in g))
    print('  by depth band:',' | '.join('%.0f(%.0f)%d'%(100*csh((~s.fair)*1.,s.who)[0],100*csh((~s.fair)*1.,s.who)[1],len(s)) for k,s in H.groupby('b')))
    d5=np.floor(H['dir']/5); l5=np.floor(H.la/5); Hq=H.assign(at_=H.turn.abs(),adir=H['dir'].abs())
    print('  slopes, points of foul share per 10 deg: |turn| raw %.1f(%.1f)'%tuple(10*x for x in slope(Hq,'at_',np.zeros(len(H)))),'| |turn| at held dir(5 deg) %.1f(%.1f)'%tuple(10*x for x in slope(Hq,'at_',d5)),'| |turn| at held dir and launch(5 deg) %.1f(%.1f)'%tuple(10*x for x in slope(Hq,'at_',d5*100+l5)),'| launch at held dir %.1f(%.1f)'%tuple(10*x for x in slope(Hq,'la',d5)))
    for nm,m in (('pull side dir>10',Hq['dir']>10),('oppo side dir<-5',Hq['dir']<-5),('middle',(Hq['dir']>=-5)&(Hq['dir']<=10))):
        s=Hq[m]; print('    %s n=%d: |turn| at held dir(5) %.1f(%.1f)'%((nm,len(s))+tuple(10*x for x in slope(s,'at_',np.floor(s['dir']/5)))),'| and launch(5) held %.1f(%.1f)'%tuple(10*x for x in slope(s,'at_',np.floor(s['dir']/5)*100+np.floor(s.la/5))))
    # chosen after seeing the two-way: dir at which half go foul, by |turn| bin, each side (linear interpolation on 2.5-degree bins with 40+ balls)
    for lo,hi in ((0,10),(10,20),(20,30),(30,40),(40,99)):
        s=Hq[(Hq.at_>=lo)&(Hq.at_<hi)]; g=s.groupby(np.floor(s['dir']/2.5)*2.5+1.25); p=g.apply(lambda x:(~x.fair).mean()); n=g.size(); p=p[n>=40]; x=p.index.values; v=p.values; out=[]
        for sgn in (1,-1):
            mk=(x*sgn>0); xs,vs=x[mk]*sgn,v[mk]; o=np.argsort(xs); xs,vs=xs[o],vs[o]; c=np.flatnonzero((vs[:-1]<.5)&(vs[1:]>=.5)); out.append(sgn*(xs[c[0]]+(0.5-vs[c[0]])/(vs[c[0]+1]-vs[c[0]])*(xs[c[0]+1]-xs[c[0]])) if len(c) else np.nan)
        print('    |turn| %d-%d n=%d: half foul at dir pull %+.1f, oppo %+.1f, middle of fair window %+.1f, width %.1f'%(lo,hi,len(s),out[0],out[1],(out[0]+out[1])/2,out[0]-out[1]))
    for nm,m in (('pull side dir>5',Hq['dir']>5),('oppo side dir<-5',Hq['dir']<-5)):
        s=Hq[m]; print('    %s: |dir| raw %.1f(%.1f)'%((nm,)+tuple(10*x for x in slope(s,'adir',np.zeros(len(s))))),'| |dir| at held |turn|(5) and launch(5) %.1f(%.1f)'%tuple(10*x for x in slope(s,'adir',np.floor(s.at_/5)*100+np.floor(s.la/5))),'| at held depth band too %.1f(%.1f)'%tuple(10*x for x in slope(s,'adir',np.floor(s.at_/5)*1000+np.floor(s.la/5)*10+s.b)))
V=T[T.trk&T.bt].reset_index(drop=True)
if 'B' in parts:
    print('\n== B hard air balls'); twoway(V[(V.ev>=95)&(V.la>=25)],'95 up, launch 25 up')
if 'C' in parts:
    print('\n== C'); twoway(V[(V.ev>=85)&(V.ev<95)&(V.la>=25)],'85 to 95, launch 25 up'); twoway(V[(V.ev<85)&(V.la>=25)],'under 85, launch 25 up')
    twoway(V[(V.ev>=95)&(V.la<25)],'95 up, launch under 25 (side row)')
if 'D' in parts:
    print('\n== D tracked fouls 95 up by launch'); q=b[b.trk]; h=q[q.ev>=95]; LB=[(-91,0,'under 0'),(0,25,'0 to 25'),(25,50,'25 to 50'),(50,91,'50 up'),(60,91,'60 up'),(70,91,'70 up')]
    print(' tracked fouls %d, 95 up %d'%(len(q),len(h)),f(q.hard,q.who))
    for lo,hi,nm in LB:
        m=(q.la>=lo)&(q.la<hi); s=q[m]; fa=a[a.trk&(a.la>=lo)&(a.la<hi)]
        print('  %-9s fouls n=%d, 95 up %d = %.2f of 100 hard fouls; hard share of fouls here'%(nm,len(s),(s.ev>=95).sum(),100*(s.ev>=95).sum()/len(h)),f(s.hard,s.who),'| fair here n=%d hard'%len(fa),f(fa.hard,fa.who),'| ev pcts 50/90/99/99.9 fouls',np.round(np.percentile(s.ev,[50,90,99,99.9]),1),'fair',np.round(np.percentile(fa.ev,[50,90,99,99.9]),1) if len(fa) else '')
    for y in (2024,2025,2026): s=h[h.y==y]; print('  %d hard fouls %d: under 0 %.1f, 0-25 %.1f, 25-50 %.1f, 50 up %.2f'%(y,len(s),100*(s.la<0).mean(),100*((s.la>=0)&(s.la<25)).mean(),100*((s.la>=25)&(s.la<50)).mean(),100*(s.la>=50).mean()))
    print(' fouls by speed class, launch pcts 10/50/90: ',' | '.join('%s: %s n=%d'%(nm,np.round(np.percentile(q.la[m],[10,50,90]),0),m.sum()) for nm,m in (('under 75',q.ev<75),('75-85',(q.ev>=75)&(q.ev<85)),('85-95',(q.ev>=85)&(q.ev<95)),('95 up',q.ev>=95))))
    print(' fouls: share with launch 50 up by speed class',' | '.join('%s %.1f'%(nm,100*(q.la[m]>=50).mean()) for nm,m in (('under 75',q.ev<75),('75-85',(q.ev>=75)&(q.ev<85)),('85-95',(q.ev>=85)&(q.ev<95)),('95 up',q.ev>=95))))
    hb=h[h.bt]; print(' hard fouls with bat tracking %d: |turn| pcts 10/50/90/99'%len(hb),np.round(np.percentile(hb.turn.abs(),[10,50,90,99]),0),'| fair hard same',np.round(np.percentile(a[a.trk&a.bt&(a.ev>=95)].turn.abs(),[10,50,90,99]),0),'| dir pcts 10/50/90',np.round(np.percentile(hb['dir'],[10,50,90]),0))
    print(' Table 6 check: foul share of tracked touched, 95 up',f((~T.fair)[T.trk&(T.ev>=95)]*1.,T.who[T.trk&(T.ev>=95)]),'| 95 up and launch 25 up',f((~T.fair)[T.trk&(T.ev>=95)&(T.la>=25)]*1.,T.who[T.trk&(T.ev>=95)&(T.la>=25)]))
