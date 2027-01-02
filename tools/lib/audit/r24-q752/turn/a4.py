import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/turn'); from steps import *
m=mlb(); o=ours(); SI,HT=thirds(m); M=cuts(prep(m),SI,HT); U=cuts(prep(o),SI,HT)
print('##### (c) noise added to ours')
rng=np.random.default_rng(752)
for s in (0,1.0,1.5,2.0):
    x=o.assign(bs=o.bs+rng.normal(0,s,len(o))) if s else o; Un=prep(x); print('== ours + noise SD %.1f: within-unit SD %.2f (MLB %.2f)'%(s,Un.d.std(),M.d.std())); show('ours all',Un,False,False)
    for k,kn in enumerate(('fast','break','off')): show('ours '+kn,Un[Un.kind==k],False,False)
    if s==1.5:
        for k,kn in enumerate(('all','fast','break','off')): show('ours+1.5 '+kn,Un if k==0 else Un[Un.kind==k-1],False,True)
print('MLB observed for reference'); show('MLB all',M,True,False); [show('MLB '+kn,M[M.kind==k],True,False) for k,kn in enumerate(('fast','break','off'))]
sd=M.d.std(); print('attenuation of a linear slope if MLB noise SD 1.0: x%.3f ; 1.5: x%.3f ; (obs within-unit SD %.2f, clipped at 10)'%(1-1/sd**2,1-2.25/sd**2,sd))
print('\n##### (d) fastballs: miss share by 1-mph step -8..+8')
def line(q): 
    n=np.array([(q.k==s).sum() for s in ST]); v=np.array([100*(q.res[q.k==s]==0).mean() if (q.k==s).sum()>=100 else np.nan for s in ST]); return v
def errs(q,isM):
    (sh,_,_,_,_),(es,_,_,_,_)=curve(q,isM,B=150); return es[:,0]
F=lambda q:q[q.kind==0].reset_index(drop=True); Mf,Uf=F(M),F(U)
print('step                  ',fmt(ST,'%5d'))
for nm,f in (('all fastballs',lambda q:q.kind==0),('under 93',lambda q:q.v==0),('93 to 96',lambda q:q.v==1),('96 up',lambda q:q.v==2),('low third',lambda q:q.ht==0),('mid third',lambda q:q.ht==1),('high third',lambda q:q.ht==2),('<2 strikes',lambda q:~q.two),('2 strikes',lambda q:q.two)):
    a=Mf[f(Mf)].reset_index(drop=True); b=Uf[f(Uf)].reset_index(drop=True); la,lb=line(a),line(b)
    print('MLB  %-17s'%nm,fmt(la)); print('   se               ',fmt(errs(a,True),'%5.1f')); print('ours %-17s'%nm,fmt(lb)); print('   ours-MLB         ',fmt(lb-la,'%+5.1f'))
print('\nMLB fastballs with swing length cuts (miss share by step)')
for nm,f in (('sl<6.0',lambda q:q.sl<6),('sl>=6.0',lambda q:q.sl>=6),('sl 6.5-7.5',lambda q:(q.sl>=6.5)&(q.sl<7.5)),('sl>=7.5',lambda q:q.sl>=7.5)):
    a=Mf[f(Mf)]; print('MLB %-12s'%nm,fmt(line(a)),' share of step',fmt([100*(a.k==s).sum()/max((Mf.k==s).sum(),1) for s in (-6,0,6)],'%.0f'))
print('MLB fastballs: mean swing length by step',fmt([Mf.sl[Mf.k==s].mean() for s in ST],'%5.2f'))
print('   by outcome at step: miss',fmt([Mf.sl[(Mf.k==s)&(Mf.res==0)].mean() for s in ST],'%5.2f'))
print('                      foul',fmt([Mf.sl[(Mf.k==s)&(Mf.res==1)].mean() for s in ST],'%5.2f'))
print('                      fair',fmt([Mf.sl[(Mf.k==s)&(Mf.res==2)].mean() for s in ST],'%5.2f'))
print('\n##### ours, engine terms, fastballs')
Uf['tpart']=Uf.dv-Uf.dvT; Uf['kp']=np.round(Uf.push).astype(int)
print('push (the engine\'s own mph over usual, capped 3.11): mean %.2f sd %.2f p1 %.1f p10 %.1f p50 %.1f p90 %.1f max %.2f ; share at cap %.1f'%(Uf.push.mean(),Uf.push.std(),*np.percentile(Uf.push,[1,10,50,90]),Uf.push.max(),100*(Uf.push>=3.10).mean()))
print('corr(d, push) %.2f ; corr(d, timing part) %.2f ; mean timing part by step'%(np.corrcoef(Uf.d,Uf.push)[0,1],np.corrcoef(Uf.d,Uf.tpart)[0,1]),fmt([Uf.tpart[Uf.k==s].mean() for s in ST],'%5.2f'))
print('mean push by step     ',fmt([Uf.push[Uf.k==s].mean() for s in ST],'%5.2f'))
print('mean |tm-at| by step  ',fmt([(Uf.tm[Uf.k==s]+20.1).abs().mean() for s in ST],'%5.1f'))
print('miss share by PUSH step (rounded), -8..+3:',fmt([100*(Uf.res[Uf.kp==s]==0).mean() if (Uf.kp==s).sum()>100 else np.nan for s in range(-8,4)]))
print('   share of swings                  :',fmt([100*(Uf.kp==s).mean() for s in range(-8,4)]))
print('miss share by push step within timing band (tm - at, ms): rows band; cols push -6,-4,-2,0,+2,+3')
for a,b in ((-99,-30),(-30,-15),(-15,-5),(-5,5),(5,15),(15,30),(30,99)):
    z=Uf[(Uf.tm+20.1>=a)&(Uf.tm+20.1<b)]; print('   %4d to %3d  share %4.1f |'%(a,b,100*len(z)/len(Uf)),fmt([100*(z.res[z.kp==s]==0).mean() if (z.kp==s).sum()>=50 else np.nan for s in (-6,-4,-2,0,2,3)]))
# counterfactual: recompute miss with push effect removed (late factor without exp(U.late*push)): reach_cf
L0=0.2423; at=-20.1114; u0=(Uf.tm-at)/80
# reach = R0*exp(-cost*late*u0^2) ; late = exp(L0*push)*other ; so ln(reach/R0) = -C*exp(L0*push) with C=cost*other*u0^2 ; unknown R0 -> use reach at this row: need R0. approximate R0 from rows with |u0| small
print('reach: mean by push step',fmt([Uf.reach[Uf.kp==s].mean() for s in range(-8,4)],'%5.2f'))
print('miss by reason: timing past 80ms of 100 misses %.1f ; |off|>reach the rest'%(100*Uf.bytime[Uf.res==0].mean()))
for k,kn in ((1,'breaking'),(2,'off-speed')):
    x=U[U.kind==k].reset_index(drop=True); x['tpart']=x.dv-x.dvT; print('ours %s: mean timing part of d by step'%kn,fmt([x.tpart[x.k==s].mean() for s in ST],'%5.2f')); print('     mean tm by step',fmt([x.tm[x.k==s].mean() for s in ST],'%5.1f')); print('     miss-by-timing-alone share of swings by step',fmt([100*((x.res==0)&(x.bytime==1))[x.k==s].mean() for s in ST]))
    x['k2']=np.round(x.d-x.tpart+x.tpart.mean()).astype(int); print('     miss share by step of bat speed WITHOUT the timing loss',fmt([100*(x.res[x.k2==s]==0).mean() if (x.k2==s).sum()>100 else np.nan for s in ST]))
Uf['k2']=np.round(Uf.d-Uf.tpart+Uf.tpart.mean()).astype(int); print('ours fastballs: miss share by step of bat speed WITHOUT the timing loss',fmt([100*(Uf.res[Uf.k2==s]==0).mean() if (Uf.k2==s).sum()>100 else np.nan for s in ST]))
