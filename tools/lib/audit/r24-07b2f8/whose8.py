# 7b2f8 (631), 4: second toward first: of 100 balls 90 mph up at a given distance from the second baseman's usual spot (583's rule, the same for both), everything tracked: who had it, who is charged when it got through; MLB and ours.   run.py whose8.py ARM ..
import sys; V_=sys.argv[1:]; sys.argv=['x','YEARS=2024,2025,2026']; from lib66 import *
q=pd.read_pickle('/root/w/q.pkl').reset_index(drop=True); h=pd.read_pickle('/root/w/ht.pkl'); S=np.fromfile('/root/w/st-M.f32','f4').reshape(-1,16); ds,dp=S[:,4],S[:,5]; ds1,dp1=S[:,0],S[:,1]; t=h.t.values; ft=dp*np.sin(np.radians(np.clip(t-ds,-80,80))); ev=q.ev.values; C=np.diff(np.c_[np.zeros(128),charge()],axis=1); BN=((-15,-10),(-10,-5),(-5,0),(0,5),(5,10),(10,15),(15,20),(20,25),(25,30),(30,40)); r=np.random.default_rng(2)
COL=['2B out','1B out','other out','2B hit/err','1B hit/err','thru ch.2B','thru ch.1B','thru ch.SS','2B rate']
def row(who,out,ch,w=1.):   # who had it (0 none: through), out, charged spot of a ball through
    thr=who>=7; f=lambda k:100*np.average(k,weights=w) if len(k) else np.nan; w=np.ones(len(who))*w; a=[f((who==4)&out),f((who==3)&out),f(out&~np.isin(who,(3,4))),f((who==4)&~out),f((who==3)&~out),f(thr&(ch==4)),f(thr&(ch==3)),f(thr&(ch==6))]; d=a[0]+a[3]+a[5]; return a+[100*a[0]/d if d else np.nan]
def show(n,ftx,who,out,ch,k):
    print(' ',n)
    for a,b in BN: g=k&(ftx>=a)&(ftx<b); print('    %3d to %3d  n %6d  '%(a,b,g.sum())+' '.join('%10.1f'%v for v in row(who[g],out[g],ch[g])))
for R,nm in ((None,'both hands'),(True,'v R'),(False,'v L')):
    k=(ev>=90)&((q.R.values==R) if R is not None else True); print('==',nm,'| of 100 balls: '+' '.join('%10s'%c for c in COL)); j=h.htr.isin([1,2]).values|(q.pos.values<7); show('MLB (hits joined or a like one\'s)',ft,q.pos.values,q.out.values.astype(bool),h.hp.fillna(0).values,k)
    for a in V_:
        o=np.fromfile('/root/w/t/%s-T.f32'%a,'f4').reshape(-1,28); o=o[o[:,15]==0]; i=o[:,0].astype(int); who=o[:,2].astype(int)+1; out=o[:,18]==0; out&=o[:,1]!=7; c=ck(q.R.values[i],t[i],ev[i]); u=r.random(len(i)); ch=3+(u[:,None]>np.cumsum(C[c],1)).sum(1).clip(0,3); show('ours '+a,ft[i],who,out,ch,k[i])
A=pd.read_pickle('/root/w/oaa.pkl'); lh=((A.hit==1)&(A.ev>=0)); print('Savant lists, 2024-26: hits %d, of them "Back" %d; outs and errors %d, "Back" %d. Our low balls through %d; hits through with a partner %d (alone %d)'%(lh.sum(),(lh&(A.way=='Back')).sum(),(~lh).sum(),((~lh)&(A.way=='Back')).sum(),(q.pos>=7).sum(),h.htr.isin([1,2]).sum(),(h.htr==1).sum()))
