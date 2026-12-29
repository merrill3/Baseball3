# 7b2f11 (664), part 4's readings on place11.py.   python3 -I -W ignore place11b.py CHECK | PLACE | HOLD
import sys; W=sys.argv[1]; exec(open('place11.py').read()); FN=['0-3','3-6','6-10','10-15','15-20','20+']
if W=='CHECK':
    th,rm,t1,sp,lost,i=work('today'); rec=o0.thru.values; first=G[:,16]; k=(first>=2)&(G[:,19]==0)&~ends; print('the paper against the seasons, today: through of 1,000 paper %.1f, recorded %.1f'%(1000*th.mean(),1000*rec.mean())); same=(i+2==first)&~np.isnan(rm); print('stopped standing by an infielder %d: the same man %.1f of 100, his place within 5 ft %.1f, middle difference %.1f ft'%(k.sum(),100*same[k].mean(),100*(np.abs(rm-G[:,17])<=5)[k&same].mean(),np.nanmedian((rm-G[:,17])[k&same])))
    for l,h in ((-91,-5),(-5,0),(0,3),(3,5),(5,8),(8,10)): m=(np.floor(o0.la+.5)>=l)&(np.floor(o0.la+.5)<h); print('  launch %d to %d: paper %.1f recorded %.1f of 100'%(l,h,100*th[m].mean(),100*rec[m].mean()))
if W in('PLACE','HOLD'): OO,MM=ruler(),mlbs(); PL=place_of()
def table(th,sel=lambda z:np.ones(len(z),bool)):
    R=[]
    for k in range(6):
        v=[]
        for m,o in zip(MM,OO): o['T']=th; m['T']=m.thru*1.; x=m[sel(m)&(m.f>=F6[k])&(m.f<F6[k+1])]; y=o[sel(o)&(o.f>=F6[k])&(o.f<F6[k+1])]; v.append((*sh(x,y,'T'),1000*len(x)/len(m)))
        R.append(np.mean(v,0))
    return np.array(R)
if W=='PLACE':
    print('through of 100 by feet from the nearest man\'s usual spot (%s), ours on MLB\'s speeds; last: ours less MLB of 1,000 low balls, 0-10 ft; 10-20; 20+; all'%' '.join(FN)); w=None
    def line(n,th,base=None):
        R=table(th); g=lambda a,b:(R[a:b,2]*(R[a:b,1]-R[a:b,0])/100).sum(); print('  %-34s'%n,' '.join('%5.1f'%v for v in R[:,1]),'| %+5.1f %+5.1f %+5.1f; %+5.1f'%(g(0,3),g(3,5),g(5,6),g(0,6)),'' if base is None else '| hands changed, of 1,000 of ours: to an outfielder %.1f, away %.1f'%(1000*np.maximum(th-base,0).mean(),1000*np.maximum(base-th,0).mean())); return R
    R=table(o0.thru.values*1.); print('  %-34s'%'MLB',' '.join('%5.1f'%v for v in R[:,0]),'| balls of 1,000:',' '.join('%.0f'%v for v in R[:,2])); line('the seasons themselves',o0.thru.values*1.)
    for f in FORM:
        MG=margins(f); a=work(f,MG=MG); line(f+', our place',a[0])
        for n,kw in (("MLB's place, or deeper if late",dict(place=PL)),("MLB's place only",dict(place=PL,strict=True))): b_=work(f,MG=MG,**kw); line('  '+n,b_[0],a[0])
        c=work(f,MG=MG,hot=False); d=work(f,MG=MG,hot=False,place=PL); print('  legs alone (nothing lost): place changes %.2f of 1,000; middle place ours %.0f, MLB\'s %.0f ft; lost near the man (0-6 ft) %.1f -> %.1f of 100'%(1000*np.abs(c[0]-d[0]).mean(),np.nanmedian(a[1]),np.nanmedian(work(f,MG=MG,place=PL)[1]),100*a[4][OO[0].f.values<6].mean(),100*work(f,MG=MG,place=PL)[4][OO[0].f.values<6].mean()))
if W=='HOLD':
    from scipy.optimize import minimize
    MG=margins('today'); x=work('today',MG=MG,hot=False,place=PL); q=work('today',MG=MG); sp=x[3]; base=x[0]; err=lambda ev,p=6:100/(1+np.exp(-({3:-4.33,4:-4.46,5:-3.78,6:-4.09}[p]+.104*(np.clip(ev,60,95)/10-9))))
    print('chance of not holding it (of 100) that would bring legs that lose nothing, at MLB\'s place, to MLB\'s through; seconds to spare there 10 50 90; what BALL.quick lets by there today, of 100 (all it loses)')
    for n,lo,hi in (('under 3 degrees',-91,3),('3 to 10',3,10)):
        print(' ',n)
        for (l,h),en in zip(EB,EN):
            sel=lambda z:ins(z,lo,hi)&(z.ev>=l)&(z.ev<h); B=table(base,sel); Q=table(q[4],sel); row=[]
            for k in range(4): z=OO[0]; m=np.asarray(sel(z)&(z.f>=F6[k])&(z.f<F6[k+1])); row.append('%s ft: MLB %4.1f legs %4.1f need %5.1f (%s) %4.1f'%(FN[k],B[k,0],B[k,1],100*(B[k,0]-B[k,1])/(100-B[k,1]),' '.join('%.2f'%v for v in np.quantile(sp[m],[.1,.5,.9])),Q[k,1]))
            print('   %-7s'%en,' | '.join(row))
    # one smooth chance in speed and seconds to spare, on the boxes within 10 ft and under 3 degrees
    cells=[]
    for (l,h) in EB:
        for k in range(3):
            m=MM[0]; z=OO[0]; a=m[np.asarray(ins(m,-91,3)&(m.ev>=l)&(m.ev<h)&(m.f>=F6[k])&(m.f<F6[k+1]))]; i_=np.flatnonzero(np.asarray(ins(z,-91,3)&(z.ev>=l)&(z.ev<h)&(z.f>=F6[k])&(z.f<F6[k+1]))); cells.append((a.thru.mean(),len(a),i_))
    ev=o0.ev.values; pf=lambda b,i_:1/(1+np.exp(-(b[0]+b[1]*(ev[i_]-90)/10+b[2]*np.clip(sp[i_],-.3,1.5))))
    f=lambda b:sum(w*((base[i_]+(1-base[i_])*pf(b,i_)).mean()-t)**2/max(t*(1-t),.003) for t,w,i_ in cells); s=min((minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=600)) for x0 in ([-3,.5,-2],[-2,1,-4])),key=lambda z:z.fun); b=s.x; print('one smooth chance: logit = %.2f %+.2f per 10 mph over 90 %+.2f per second to spare; misfit %.1f over %d boxes less 3'%(*b,s.fun,len(cells)))
    print('   of 100, at',' '.join('%d'%v for v in (70,80,90,100,110)),'mph; and err\'s fumble (an error, the infield keeps the ball) short, third')
    for g in (0.,.2,.4,.8): print('   %.1f s to spare: '%g,' '.join('%5.1f'%(100/(1+np.exp(-(b[0]+b[1]*(v-90)/10+b[2]*g)))) for v in (70,80,90,100,110)))
    print('   err: short',' '.join('%5.1f'%err(v) for v in (70,80,90,100,110)),'; third',' '.join('%5.1f'%err(v,5) for v in (70,80,90,100,110)))
