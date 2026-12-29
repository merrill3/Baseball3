# 7b2f12 (666), part 4: on paper, one set of legs and no door, the race at first deciding out or hit, at our meeting place and at MLB's. 665's paper (place11.py) with groundBall's race worked for each stop. Nothing fitted.   python3 -I -W ignore paper12.py CHECK | THREE [ARM=meas2]
import sys; MODE=sys.argv[1]; ARM_=next((a[4:] for a in sys.argv if a.startswith('ARM=')),'like2'); sys.path.insert(0,'.')
sys.argv=['x','CHECK','ARM='+ARM_]; exec(open('../r24-07b2f11/place11.py').read()); N=np.arange(n)
KD=np.concatenate([(lambda a,k:k[(a[:,1].astype(float)<9.5)&(a[:,5]!=-1)&(a[:,5]!=-3)&(a[:,23]==0)])(np.fromfile('/root/w/s651/%s-%d.f32'%(ARM,q),'f4').reshape(-1,102),np.fromfile('/root/w/s651/%s-%d.f32.kind'%(ARM,q),'f4').reshape(-1,12)) for q in SEEDS]).astype(float)
TB,HU,C1,C2=KD[:,5],KD[:,6],KD[:,7],KD[:,8]; TF=KD[:,9:12]; BG={1:(63.64,63.64),2:(0.,127.28),3:(-63.64,63.64),4:(0.,0.)}; LG=lambda m:1/(1+np.exp(-np.clip(m/.07,-60,60))); outs=o0.outs.values
FUM=np.array([((KD[:,0]==3)&(o0.who.values==q)).sum()/np.isin(KD[(o0.who.values==q),0],(2,3)).sum() for q in (2,3,4,5)])
def race(i,k,t,dive=False):   # the play as groundBall makes it: the chance of an out, the margin of the play chosen, the base
    px,py=X[N,k],Y[N,k]; sx,sy=S[N,i,0],S[N,i,1]; re,v,xf,ar=[G[N,i*4+q] for q in range(4)]; d=np.maximum(np.hypot(px-sx,py-sy),1e-6); go=np.minimum(np.maximum(d-4.4,0),runD(t-re,v)); qx,qy=sx+(px-sx)*go/d,sy+(py-sy)*go/d; ran=.0165*np.maximum(0,go-8); up=t+.6*dive
    tt=lambda D:.05+D/(ar*1.46667*(.9-.22*np.clip((D-100)/200,0,1)))
    def at(b): D=np.hypot(px-BG[b][0],py-BG[b][1]); rd=up+np.maximum(.3,xf-.253)+.55*ran if b==2 else up+xf+ran; c=np.where(i==0,C2,C1) if b==1 else 0; return np.where(D<22,up+runT(np.hypot(qx-BG[b][0],qy-BG[b][1]),v),np.maximum(rd-(HU if b==1 else 0)+tt(D),c)),D
    t1,_=at(1); m=TB-t1; base=np.ones(n,int); two=outs==2
    for b in (2,3,4):
        tb,D=at(b); mb=np.where(TF[:,b-2]>0,TF[:,b-2]-tb,-9); ask=np.where(i==0,.45,.12) if b==2 else np.where(D<22,.12,99) if b==3 else .6; pick=np.where(two,mb>m,mb>ask)&(TF[:,b-2]>0); m=np.where(pick,mb,m); base=np.where(pick,b,base)
    p=LG(m); f=FUM[i]; return f+(1-f)*p,m,base
def three(form,place=None,door=False,quick=None,edge=True):   # chance of an out (errors in), an infield hit, through
    F=dict(FORM.get(form,FORM['today'])); 
    if form=='own': FORM['own']=dict(after={p:(0,1) for p in (3,4,5,6)},quick=FORM['today']['quick'])
    F=FORM[form]; M,OWN,GAP,BK,PICK=margins(form); Q=quick or F['quick']; f=M>=0; can=f.any(2); easy=M.max(2)
    if place is None: k=np.where(can,(OWN>=0).argmax(2),LAST-1)
    else: kt=np.clip(np.rint((place-40)/STEP),0,LAST-1).astype(int); g=f&(np.arange(NR)[None,None,:]>=kt[...,None]); k=np.where(g.any(2),g.argmax(2),np.where(can,NR-1-f[:,:,::-1].argmax(2),LAST-1))
    t=np.where(can,Tn[N[:,None],k],99.); H_=lambda s:np.minimum(Q[2],Q[0]*np.exp(np.clip(-Q[1]*(s-1),-50,5))); i=t.argmin(1); any_=can.any(1); t1=t[N,i]; h=H_(t1); po,mg,bs=race(i,k[N,i],np.where(any_,t1,9.))
    t2=t.copy(); t2[N,i]=98.; i2=t2.argmin(1); has2=can[N,i2]&(i2!=i); po2,_,_=race(i2,k[N,i2],np.where(has2,t2[N,i2],9.))
    if door: far=((PICK>=0)&(r>=125)&(r<=FAR)).any(2); late=((PICK>=1.5)&(r>=125)&(r<=FAR)).any(2)
    else: far=late=np.zeros((n,4),bool)
    ni=lambda Z,i:(Z&(np.arange(4)[None]!=i[:,None])).any(1); fa=far.any(1); e=np.zeros(n); E=F.get('edge') if edge else None
    if E: x=np.array([E.get(p,E[0]) for p in (3,4,5,6)])[i]; e=np.minimum(.95,F.get('k',1)**BK[N,i,k[N,i]]*x[:,0]*np.exp(-np.maximum(0,easy[N,i]-x[:,2])/x[:,1]))
    near=np.where(GAP<=4,M,-9); dv=near.max(2); pd_=np.where(dv>-.35,1/(1+np.exp(-(dv+.12)/.06)),0.); j=pd_.argmax(1); pdm=pd_[N,j]; kj=near[N,j].argmax(1); pod,_,_=race(j,kj,Tn[N,kj],True)
    by=h*Q[3]; dr=ni(far,i)|late[N,i]; held=(1-h)*(1-e)   # got by; the next man, the door, or through. knocked down or an edge ball: a hit
    A1=held*po+by*has2*po2; H1=held*(1-po)+(1-h)*e+h*(1-Q[3])+by*(has2*(1-po2)+(~has2)*dr); A0=pdm*pod; H0=pdm*(1-pod)+(1-pdm)*fa; D1=by*(~has2)*dr; D0=(1-pdm)*fa; A_=np.where(any_,A1,A0); H=np.where(any_,H1,H0); DR=np.where(any_,D1,D0)
    pa,ia,ta,ma=AIR; ha=H_(ta); air_=ma>-.4; kn=ha*(1-Q[3])*(pa>.5)*air_; ct=(1-ha*Q[3]-kn)*pa*air_; aw=1-kn-ct; al=air_&any_&(ia==i); dl=(ni(far,i)|late[N,i])*1.; A_=ct+aw*np.where(al,0,A_); DR=aw*np.where(al,dl,DR); H=kn+aw*np.where(al,dl,H)
    rec=np.stack([(o0.who.values<6)&~o0.hit.values,(o0.who.values<6)&o0.hit.values,o0.who.values>=6],1)*1.; P=np.stack([A_,H,1-A_-H],1); keep=(o0.who.values<2)|(ENDS_&~any_); P=np.where(keep[:,None],rec,P); en=ENDS_&~keep; P[en,1]+=P[en,2]; P[en,2]=0; return P,np.where(keep,0,DR),dict(i=i,k=k[N,i],m=mg,b=bs,any=any_,rec=rec,t=t1)
if MODE=='CHECK':
    P,D,x=three('today',door=True); rec=x['rec']; F1=lambda a:' '.join('%.1f'%(1000*v) for v in a.mean(0)); print('%s, today with the door, of 1,000 low balls: out hit through: paper %s, seasons %s; the door paper %.1f, seasons %.1f'%(ARM,F1(P),F1(rec),1000*D.mean(),1000*((KD[:,0]==4)&o0.who.between(2,5).values&o0.hit.values).mean()))
    for nme,s in (('nobody on',o0.bases.values==0),('men on',o0.bases.values>0)): print('  ',nme,F1(P[s]),';',F1(rec[s]))
    for a,b in ((0,75),(75,85),(85,95),(95,105),(105,200)): s=(o0.ev.values>=a)&(o0.ev.values<b); print('   %d-%d mph'%(a,b),F1(P[s]),';',F1(rec[s]))
    k=(G[:,16]>=2)&(G[:,19]==0)&~ENDS_&x['any']; s=(x['i']+2==G[:,16]); print('same man %.1f of 100; place within 5 ft %.1f'%(100*s[k].mean(),100*(np.abs(r[x['k']]-G[:,17])<=5)[k&s].mean()))
    z=k&s&(KD[:,0]==2)&(o0.who.values==G[:,16])&(KD[:,4]==0); d=x['m']-KD[:,3]; q=z&(x['b']==KD[:,2]); print('plays made %d: the same base %.1f of 100; my margin less the game\'s, s, 10 50 90: %.3f %.3f %.3f'%(z.sum(),100*q.sum()/z.sum(),*np.quantile(d[q],[.1,.5,.9])))
else:
    KEEP={k:v for k,v in globals().items() if k in('three','FORM','S','G')}; PL=place_of(); PT=three('today',door=True)[0]; VV=[('the seasons',None),('today, the door in',PT)]
    J=[('today\'s legs, no door','today',{}),('own legs, no door','own',{}),('P0 with its hands','P0',{}),('P0\'s legs, today\'s hands','P0',dict(quick=(.22,4.9,.17,.66),edge=False))]
    for nme,f,kw in J: VV+=[(nme+'; ours',three(f,**kw)[0]),(nme+"; MLB's",three(f,place=PL,**kw)[0])]
    VV[0]=('the seasons',three('today',door=True)[2]['rec']); NOPRINT=1; sys.argv=['x',ARM]; exec(open('ways12.py').read()); MM,OO=load(ARM); PM,PO=[(np.zeros(len(m)),mix(m)) for m in MM],[mix(o) for o in OO]; YM=ym(MM[0])[:3]; assert len(OO[0])==len(VV[0][1])
    R=np.random.default_rng(5); GA=pd.factorize(MM[0].game_pk)[0]; WM=[R.poisson(1,GA.max()+1)[GA].astype(float) for _ in range(30)]; WO=[R.poisson(1,len(OO[0])).astype(float) for _ in range(30)]
    fe=lambda z:np.digitize(z.f,F6[1:-1]); sp=lambda z:np.digitize(z.ev,EB[1:-1])
    for ttl,c,NN in (('feet',fe,FN),('speed',sp,EN),('feet, balls under 85 mph',lambda z:np.where(z.ev<85,fe(z),6),FN+['rest']),('feet, 85 up',lambda z:np.where(z.ev>=85,fe(z),6),FN+['rest'])):
        nb=len(NN); print('== %s, by %s (%s), ours less MLB of 1,000 low balls: out | infield hit | through ; in all; the largest miss in any band'%(ARM,ttl,' '.join(NN)))
        bm,bo=[c(m) for m in MM],[c(o) for o in OO]
        for q,(nme,P) in enumerate(VV):
            Y=[P[:,j] for j in range(3)]; t=[table(PM[i],bm[i],PO[i],bo[i],YM,Y,nb) for i in range(3)]; D=np.mean([1000*x[2][:,None]*(x[1]-x[0]) for x in t],0)
            if q==0: a=np.mean([1000*x[2][:,None]*x[0] for x in t],0); print('  %-34s'%'MLB',' | '.join(' '.join('%5.1f'%v for v in a[:,j]) for j in range(3)),'; %.1f %.1f %.1f'%tuple(a.sum(0)))
            if q in (0,2): B=[(lambda x:1000*x[2][:,None]*(x[1]-x[0]))(table(PM[0],bm[0],PO[0],bo[0],YM,Y,nb,WM[j],WO[j])) for j in range(30)]; er=np.std(B,0); era=np.std([b.sum(0) for b in B],0)
            Z=D[:6] if nb==7 else D; print('  %-34s'%nme,' | '.join(' '.join('%+5.1f'%v for v in D[:,j]) for j in range(3)),'; %+.1f %+.1f %+.1f; %.1f'%(*Z.sum(0),abs(Z).max()))
            if q in (0,2): print('  %-34s'%'  (error)',' | '.join(' '.join('%5.1f'%v for v in er[:,j]) for j in range(3)),'; %.1f %.1f %.1f'%tuple(era))
