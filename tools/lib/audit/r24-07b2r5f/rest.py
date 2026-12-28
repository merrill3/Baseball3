# 7b2r5f parts 2 (what each thing is worth in feet), 3 (where he lets go), 5 (the luck in two parts).   python3 -W ignore rest.py > out/rest.txt
import two; from two import *
M=frame(); U=ours(); g=U[U.spare==U.pos]; Xh=np.c_[np.ones(len(g)),g.h,g.la/10,g.h*g.la/10]; co=np.linalg.lstsq(Xh,g.tp.values,rcond=None)[0]; hh=lambda d:np.c_[np.ones(len(d)),d.h,d.la/10,d.h*d.la/10]@co; ER=(g.tp-Xh@co).std()
M['air2']=hh(M); T_=np.maximum(M.air2-.5,.5); a_=20.; disc=np.maximum((a_*T_)**2-2*a_*M.ran,0); M['vc']=np.minimum(a_*T_-np.sqrt(disc),28.); M['vin']=M.vc*np.cos(np.radians(M.ang)); M['turnk']=np.clip((M.ang-30)/90,0,1)
A=M[M.year<2026].reset_index(drop=True); B=M[M.year==2026].reset_index(drop=True); E=(-9,-.2,.2,.4,.8,9)
def logit(d,cols,y,it=30):
    X=np.c_[np.ones(len(d)),d[cols].values]; b=np.zeros(X.shape[1])
    for _ in range(it): p=1/(1+np.exp(-np.clip(X@b,-30,30))); H=(X*(p*(1-p))[:,None]).T@X+1e-6*np.eye(len(b)); b=b+np.linalg.solve(H,X.T@(y-p))
    return b
def worth(d,cols,y,n=200): # each column's worth in feet of depth
    f=lambda e:(lambda b:b[2:]/b[1])(logit(e,['D3']+cols,e[y].values*1.)); v=f(d); s=np.array([f(d.iloc[np.random.default_rng(i).integers(0,len(d),len(d))]) for i in range(n)]); return v,np.std(s,0)
def tb(d,p,X=(),scale=1):
    G,O=probs(d,p,X,()); o=[O[((d.s>=a)&(d.s<b)).values].sum() for a,b in zip(E[:-1],E[1:])]; return 'tries %.1f, outs of tries %.1f, outs by seconds %s'%(100*G.mean(),100*O.sum()/G.sum(),' '.join('%.0f'%(100*x/sum(o)) for x in o))
F={'one luck, he sees it':('home','S','a'),'two lucks':('home','S','U','a'),'seen + a late throw now and then':('home','S','K','a'),'seen + even + late':('home','S','U','K','a')}; XX_={'':(),' + speed':('fast',),' + run-in':('inft',)}
def job(a): w,f,x,s,h=a; d=dict(a=A,b=B,m=M)[w]; d=d if s is None else redraw(d,0,s); fr=tuple(k for k in F[f] if k not in dict(h)); return read(d,fr,X=XX_[x],hold=dict(h))
if __name__=='__main__':
    print('PART 2, more. What each thing is worth in FEET OF DEPTH to MLB\'s runner (does he go?), 200 to 330 ft, against our clock\'s own arithmetic at 260 ft. No seconds, no luck and no clock in this reading.')
    q=lambda d:d[d.D3.between(200,330)]; fps=(thrown(np.array([270.]),88.)-thrown(np.array([250.]),88.))[0]/20; r9=lambda v:runT(np.array([90.]),np.array([v]),np.zeros(1),dict(P0,tau=TAU))[0]
    ck=dict(fast=(r9(27.)-r9(28.))/fps,arm5=-(thrown(np.array([260.]),85.5)-thrown(np.array([260.]),90.5))[0]/fps,turnk=.45/fps,none=-(ASK[0]-ASK[1])/fps); print('  a foot of depth is %.4f s on our clock'%fps); cols=['fast','arm5','turnk','none']
    UU=ours(); UU['D3']=np.hypot(UU.x,UU.y_); UU['fast']=UU.v-27.5; UU['arm5']=(UU.arm-88)/5; UU['turnk']=np.clip((UU.ang-30)/90,0,1); UU['none']=(UU.outs==0)*1.
    print('  %-22s '%'our clock'+' '.join('%s %+.1f'%(c,ck[c]) for c in cols))
    for n,d in (('MLB goes, 24-25',A),('MLB goes, 2026',B),('MLB goes, all',M),('ours goes',UU)): v,s=worth(q(d),cols,'went'); print('  %-22s '%n+' '.join('%s %+.1f (%.1f)'%(c,x,e) for c,x,e in zip(cols,v,s)))
    for n,d in (('MLB safe, of tries',M),('ours safe, of tries',UU)): d=q(d); d=d[d.went].copy(); d['safe']=~d.o.astype(bool); v,s=worth(d,cols,'safe'); print('  %-22s '%n+' '.join('%s %+.1f (%.1f)'%(c,x,e) for c,x,e in zip(cols,v,s))+' | %d outs'%d.o.sum())
    print('  (fast: a ft/s; arm5: 5 mph; turnk: the whole turn, run straight back; none: none out in place of one)')
    print('\nPART 3. Where he lets go. Seconds in the air from our own flights (sd of the reading %.2f s); the slowest run that gets him there on time (.5 s to start, 20 ft/s more each second: our fielder\'s; assumed)'%ER)
    k=M[(M.ang<45)]; n=k[k.s.between(-.6,.6)]
    for nm,d in (('all he ran in on',k),('... within .6 s of the price',n),('... and over 50 ft',n[n.ran>50])):
        v=d.vin; print('  %-32s %4d flies | speed toward the plate at the catch, ft/s, 10 25 50 75 90: %s | carried in the .95 s if he runs on: %s ft; if he slows evenly to a stop: %s ft | saved: %s s; %s s'%(nm,len(d),pct(v,'%.0f'),pct(v*.95,'%.0f'),pct(v*.475,'%.0f'),pct(v*.95*fps),pct(v*.475*fps)))
    for w,d in (('24-25',A),('2026',B)):
        r0=read(d)[1]; r1,l1=read(d,X=('inft',)); o=[]
        for sh in (.475,.95): e=d.copy(); e['rest']=e.rest-np.maximum(e.vin,0)*sh*fps; l2=read(e)[1]; v3,l3=read(e,X=('inft',)); o.append('carried %s: %+.1f points by itself; run-in then %.2f, %+.1f more'%('half' if sh<.5 else 'whole',l2-r0,v3['inft'],l3-l2))
        print('  %-6s run-in alone %.2f, %+.1f points | '%(w,r1['inft'],l1-r0)+' | '.join(o))
    print('\nPART 5. The luck in two parts (24-25; errors; 2026 with 24-25\'s numbers, points over one luck; its own). Outs by seconds over the price: under -.2, -.2 to .2, .2 to .4, .4 to .8, over .8'); mo=[M.o[(M.s>=a)&(M.s<b)].sum() for a,b in zip(E[:-1],E[1:])]; bt=np.random.default_rng(1).multinomial(85,np.array(mo)/85,4000)/.85; print('  MLB did: outs by seconds %s of 100 (error by luck %s); tries 82.2, outs of tries 2.3'%(' '.join('%.0f'%(x/.85) for x in mo),' '.join('%.0f'%x for x in bt.std(0))))
    J=[(w,f,x,s,()) for w in 'ab' for f in F for x in XX_ for s in [None]+(list(range(10)) if w=='a' else [])]+[('a','two lucks','',None,(('S',s),('U',u))) for s in (.07,.2,.3,.35,.4) for u in (0.,.15,.3,.45,.6)]
    with Pool(4) as p: R=dict(zip(J,p.map(job,J,2)))
    for x in XX_:
        l0=R[('a','one luck, he sees it',x,None,())][1]; v0=R[('a','one luck, he sees it',x,None,())][0]
        for f in F:
            v,l=R[('a',f,x,None,())]; n=list(F[f])+list(XX_[x]); e={k:np.std([R[('a',f,x,s,())][0][k] for s in range(10)]) for k in n}; u,m=R[('b',f,x,None,())]
            print('  %-42s %s | %+.1f; on 2026 %+.1f; its own %s, %+.1f\n      %s'%(f+x,' '.join('%s %.2f (%.2f)'%(k,v[k],e[k]) for k in n),l-l0,score(B,v,XX_[x])-score(B,v0,XX_[x]),' '.join('%s %.2f'%(k,u[k]) for k in n),m-R[('b','one luck, he sees it',x,None,())][1],tb(M,v,XX_[x])))
    print('\n  Both sizes held (24-25): points under the best two; home, asks; and the outs')
    bst=R[('a','two lucks','',None,())][1]
    for s in (.07,.2,.3,.35,.4):
        for u in (0.,.15,.3,.45,.6): v,l=R[('a','two lucks','',None,(('S',s),('U',u)))]; print('  seen %.2f unseen %.2f: %6.1f | home %.2f asks %+.2f | %s'%(s,u,bst-l,v['home'],v['a'],tb(M,v)))
