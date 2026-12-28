from fit7 import *; HOW_=HOW; x,D=our7(); E=EVEN(); E=E[E.swing_path_tilt.notna()]; q5=mlb6((2025,),HOW_); one=np.ones(len(x)); c=cell1(x); T1=hist1(E.u.values,cell1(E),E.w.values); T5=hist1(q5.u.values,cell1(q5),q5.w.values); fx=fifth(x,x.hm.values); fE=fifth(E,E.swing_path_tilt.values); TF=histf(E.u.values,fE,E.w.values); f5=fifth(q5,q5.swing_path_tilt.values)
print('## bound',HOW_,'| our hang 5 10 25 50 75 90 95',T(np.quantile(x.h,[.05,.1,.25,.5,.75,.9,.95]),'%.1f'))
def shape(T_): return T_/T_.sum(1,keepdims=True)
def Ff(v,WD,W):   # the fifths against their own middle: only how the turn CHANGES with the hang, so the level can't lean on it
    O=shape(histf(turn7(x,D,mk7(v,WD,W))[0],fx,one)); M_=shape(TF); O=O-O.mean(0); M_=M_-M_.mean(0); return ((O-M_)/np.sqrt(shape(TF).mean(0)+.004)*100/np.sqrt(5)).ravel()
def Ft(v,WD,W): return res1(hist1(turn7(x,D,mk7(v,WD,W))[0],c,one),T1)
def show(n,W): u,xx,di,sp,la=turn7(x,D,W); a=res1(hist1(u,c,one),T1); b=res1(hist1(u,c,one),T5); z=Ff([],[],W); print('%-34s turn table %.0f, 2025 %.0f; fifths %.0f'%(n,(a**2).sum(),(b**2).sum(),(z**2).sum()),{k:round(W[k],4) for k in ('mid','sp','rise','hg','hs','hc','bk')},'| turn 5 10 50 90 95',T(np.quantile(u,[.05,.1,.5,.9,.95]),'%.0f'),flush=True); return u
W=dict(W7); show('own hang, 625 words',W); Wa,_=fit(lambda v:Ff(v,['hg'],W),['hg'],W); show('+ under by hang (fifths only)',Wa); Wb,_=fit(lambda v:Ff(v,['hg','hs'],W),['hg','hs'],W); show('+ spread by hang too',Wb)
B=['mid','sp','rise']; W1,_=fit(lambda v:Ft(v,B,Wa),B,Wa); u=show('off-center words again, hang 1',W1); W2,_=fit(lambda v:Ft(v,B+['hc'],W1),B+['hc'],W1); show('hang freed',W2); W3,_=fit(lambda v:Ft(v,B+['bk'],W1),B+['bk'],W1); show('grip along the bat freed, hang 1',W3)
json.dump({'W1':W1,'W2':W2,'W3':W3},open(ME7+'/out/p3-%s.json'%HOW_,'w'))
print('fifths, turn at 5 10 90 95, flat to steep: MLB',' / '.join(T(wq(E.u.values[fE==i],E.w.values[fE==i],[.05,.1,.9,.95]),'%.0f') for i in range(5)),'| ours',' / '.join(T(np.quantile(u[fx==i],[.05,.1,.9,.95]),'%.0f') for i in range(5)))
print('the ceiling: of 100 touched, turn over (90 less the hang) + 0, 5, 10, 15; by fifths of hang itself')
for l,U,H,w in (('MLB',E.u.values,E.swing_path_tilt.values,E.w.values),('ours',u,x.hm.values,one),('ours, hang error 3',u,x.hm.values+np.random.default_rng(1).normal(0,3,len(x)),one)):
    k=np.digitize(H,[26,30,34,38]); print('   %-20s'%l,' / '.join(T([100*(w*(U>90-H+a))[k==i].sum()/w[k==i].sum() for a in (0,5,10,15)],'%.1f') for i in range(5)))
