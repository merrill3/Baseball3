# 7b2f11 (664), part 4's readings on place11.py.   python3 -I -W ignore place11b.py CHECK | PLACE | HOLD | CLOCK | SECOND
import sys; W=sys.argv[1]; exec(open('place11.py').read()); FN=['0-3','3-6','6-10','10-15','15-20','20+']
if W=='CHECK':
    th,rm,t1,sp,lost,i=work('today'); rec=o0.thru.values; first=G[:,16]; k=(first>=2)&(G[:,19]==0)&~ENDS_; print('the paper against the seasons, today: through of 1,000 paper %.1f, recorded %.1f'%(1000*th.mean(),1000*rec.mean())); same=(i+2==first)&~np.isnan(rm); print('stopped standing by an infielder %d: the same man %.1f of 100, his place within 5 ft %.1f, middle difference %.1f ft'%(k.sum(),100*same[k].mean(),100*(np.abs(rm-G[:,17])<=5)[k&same].mean(),np.nanmedian((rm-G[:,17])[k&same])))
    for l,h in ((-91,-5),(-5,0),(0,3),(3,5),(5,8),(8,10)): m=(np.floor(o0.la+.5)>=l)&(np.floor(o0.la+.5)<h); print('  launch %d to %d: paper %.1f recorded %.1f of 100'%(l,h,100*th[m].mean(),100*rec[m].mean()))
if W in('PLACE','HOLD','SECOND'): OO,MM=ruler(),mlbs()
if W in('PLACE','HOLD','CLOCK'): PL=place_of()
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
        R=table(th); g=lambda a,b:(R[a:b,2]*(R[a:b,1]-R[a:b,0])/100).sum(); print('  %-34s'%n,' '.join('%5.1f'%v for v in R[:,1]),'| %+5.1f %+5.1f %+5.1f; %+5.1f'%(g(0,3),g(3,5),g(5,6),g(0,6)),'' if base is None else '| hands changed, of 1,000 of ours (error, four seasons): to an outfielder %.1f (%.1f), away %.1f (%.1f)'%tuple(w for f_ in (lambda q:np.maximum(th-base,0)[q],lambda q:np.maximum(base-th,0)[q]) for v in [[1000*f_(o0.s.values==q).mean() for q in SEEDS]] for w in (np.mean(v),np.std(v,ddof=1)/2))); return R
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

if W=='CLOCK':   # 664a's row: the same men at MLB's place: how many outs at first become infield hits. The race as the engine runs it (groundBall): ball there = had it + hands + .0165 s a foot run past 8 + throw; the batter's 90 ft, .7 of his edge given back (hurry). Chance of a hit from that margin fitted on the seasons' own plays, then read again at MLB's place
    from scipy.optimize import minimize
    MG=margins('today'); M,OWN=MG[:2]; N=np.arange(n); man=G[:,16].astype(int)-2; v=np.concatenate([(lambda a,x:x[(a[:,1].astype(float)<9.5)&(a[:,5]!=-1)&(a[:,5]!=-3)&(a[:,23]==0)])(np.fromfile('/root/w/s651/%s-%d.f32'%(ARM,q),'f4').reshape(-1,102),np.fromfile('/root/w/s651/%s-%d.f32.v'%(ARM,q),'f4')) for q in SEEDS]).astype(float)
    RS=27.5; way=lambda v,L:.525-.0345*(v-RS)-.12*L+90/v+v/40; L_=o0.L.values; run=.3*way(v,L_)+.7*way(RS,L_)
    rec=(G[:,16]>=3)&(G[:,19]==0)&(o0.bases.values==0)&(o0.who.values==G[:,16])&~np.isnan(T[:,0])&(o0.code.values!=7)&(o0.caught.values==0); I=np.flatnonzero(rec); j=man[I]; g=G[I]; re,sp_,xf,ar=[g[N[:len(I)],j*4+q] for q in range(4)]
    def tt(D): u=np.clip((D-100)/200,0,1); return .05+D/(ar*1.46667*(.9-.22*u))
    def ball(k): x,y=X[I,k],Y[I,k]; d=np.hypot(x-S[I,j,0],y-S[I,j,1]); return Tn[I,k]+xf+.0165*np.maximum(0,d-4.4-8)+tt(np.hypot(x-BAG[0],y-BAG[1])),Tn[I,k],d
    OWN_=OWN[I,j]; M_=M[I,j]; has=(M_>=0).any(1); k0=np.where((OWN_>=0).any(1),(OWN_>=0).argmax(1),0); I_ok=has
    kt=np.clip(np.rint((PL[I,j]-40)/STEP),0,LAST-1).astype(int); f=M_>=0; g_=f&(np.arange(NR)[None]>=kt[:,None]); k1=np.where(g_.any(1),g_.argmax(1),NR-1-f[:,::-1].argmax(1)); a0,t0,d0=ball(k0); a1,t1,d1=ball(k1); hit=o0.hit.values[I]; ev=o0.ev.values[I]; m0,m1=run[I]-a0,run[I]-a1
    ok=has; QK=FORM['today']['quick']; kd=lambda s:np.minimum(QK[2],QK[0]*np.exp(np.clip(-QK[1]*(s-1),-50,5)))*(1-QK[3])   # knocked down: a hit whatever the race
    h0,h1=kd(t0),kd(t1); LG=lambda b,m:1/(1+np.exp(-(b[0]+b[1]*m))); full=lambda b,m,h:np.clip(h+(1-h)*LG(b,m),1e-9,1-1e-9); f_=lambda b:-np.where(hit[ok],np.log(full(b,m0[ok],h0[ok])),np.log(1-full(b,m0[ok],h0[ok]))).mean(); b=min((minimize(f_,x0,method='Nelder-Mead') for x0 in ([0,-8],[0,-14],[-1,-20])),key=lambda z:z.fun).x; race=lambda m,h:full(b,m,h)
    print('plays at first, nobody on, second short and third, standing, thrown: %d; infield hits %.1f of 100, the fit gives %.1f; logit = %.2f %+.1f a second'%(ok.sum(),100*hit[ok].mean(),100*race(m0[ok],h0[ok]).mean(),*b))
    q=np.quantile(m0[ok],[.1,.3,.5,.7,.9]); print('  the fit\'s check, by margin fifths: hits of 100 seen; fitted:',' | '.join('%.1f; %.1f'%(100*hit[ok][z].mean(),100*race(m0[ok],h0[ok])[z].mean()) for z in [np.digitize(m0[ok],np.quantile(m0[ok],[.05,.1,.2,.4]))==i for i in range(5)]))
    low=((o0.bases.values==0)).sum(); print('at MLB\'s place, or deeper if he cannot be there: by exit speed | feet deeper, middle | has it later, s | less for the run | longer throw | in all, 10 50 90 | hits of 100 now -> then | outs turned to hits of 100 outs (error) ; of 1,000 low balls with nobody on')
    tot=0
    for nme,lo,hi in (('<75',0,75),('75-85',75,85),('85-95',85,95),('95+',95,140),('all',0,140)):
        z=ok&(ev>=lo)&(ev<hi); dt=a1-a0; rn=.0165*(np.maximum(0,d1-12.4)-np.maximum(0,d0-12.4)); th_=dt-(t1-t0)-rn; P0_,P1=race(m0,h0),race(m1,h1); s_=1000*np.array([(P1-P0_)[z&(o0.s.values[I]==q_)].sum()/((o0.bases.values==0)&(o0.s.values==q_)).sum() for q_ in SEEDS]); e=np.array([100*(P1-P0_)[z&(o0.s.values[I]==q_)].sum()/(1-P0_)[z&(o0.s.values[I]==q_)].sum() for q_ in SEEDS])
        print('  %-6s %6d | %.1f | %.2f | %+.2f | %+.2f | %.2f %.2f %.2f | %.1f -> %.1f | %.1f (%.2f); %.1f (%.2f)'%(nme,z.sum(),np.median((r[k1]-r[k0])[z]),np.median((t1-t0)[z]),rn[z].mean(),th_[z].mean(),*np.quantile(dt[z],[.1,.5,.9]),100*P0_[z].mean(),100*P1[z].mean(),e.mean(),e.std(ddof=1)/2,s_.mean(),s_.std(ddof=1)/2))

if W=='SECOND':   # balls nobody could stop by BALL.after's legs (firstStop gave none) that an infielder then ran down past 125 ft by his own (firstToBall), counted in the seasons as played
    sec=(G[:,16]==-1)&o0.who.between(2,5).values&(o0.caught.values==0)&~ENDS_&(o0.code.values!=3); D_=np.hypot(o0.x,o0.y).values; per=[1000*sec[o0.s.values==q].mean() for q in SEEDS]; hits=(o0.who.between(1,5)&o0.hit).values|((o0.who.values==0)&o0.hit.values)
    print('of 1,000 low balls %.1f (seasons %s); infield hits among them %.0f of 100; they are %.0f of 100 of all infield hits (%.1f of 1,000); picked up at 10 50 90: %.0f %.0f %.0f ft; by 1B 2B 3B SS %s'%(1000*sec.mean(),' '.join('%.1f'%q for q in per),100*o0.hit.values[sec].mean(),100*(sec&hits).sum()/hits.sum(),1000*hits.mean(),*np.quantile(D_[sec],[.1,.5,.9]),' '.join('%.1f'%(1000*(sec&(o0.who.values==q)).mean()) for q in (2,3,4,5))))
    f0=OO[0].f.values; print('of 100 low balls, by feet (%s): '%' '.join(FN),' '.join('%.1f'%(100*sec[(f0>=l)&(f0<h)].mean()) for l,h in zip(F6,F6[1:]))); w=np.floor(o0.la.values+.5); print('by launch, of 1,000 low balls:',' '.join('%s %.1f'%(q,1000*(sec&(w>=l)&(w<h)).mean()) for q,(l,h) in zip(LN,LB)))
    g=lambda R,a,b:(R[a:b,2]*(R[a:b,1]-R[a:b,0])/100).sum()
    for nm,th in (('as played',o0.thru.values*1.),('those counted as through',(o0.thru.values|sec)*1.)): R=table(th); print('  %-26s'%nm,' '.join('%5.1f'%v for v in R[:,1]),'| ours less MLB, 0-10; 10-20; 20+; all: %+.1f %+.1f %+.1f; %+.1f'%(g(R,0,3),g(R,3,5),g(R,5,6),g(R,0,6)))
    print('  %-26s'%'MLB',' '.join('%5.1f'%v for v in R[:,0]))
