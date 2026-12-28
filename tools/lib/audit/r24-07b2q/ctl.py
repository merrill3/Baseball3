# 7b2q parts 1 and 4: the reader's controls, and what else MLB's choice follows.   python3 -W ignore ctl.py > out/ctl.txt
from fit import *; A,S,Z=np.arange(-.4,1.21,.05),(.05,.1,.15,.2,.3,.4,.5,.6),np.arange(0,.31,.02)
Q=read(pd.concat([ours(a,[591,592,593,594]) for a in ('h8','hb15')],ignore_index=True),K); Q=Q[Q['first']>0]; Q['first']=Q.choice.astype(int)
print('(a) our own rule (.12, no spread) read back, seasons 591 to 594 against 599 to 602')
for g,P in GR.items(): say('  '+g,fitcurve(Q[(Q.who=='1')&Q.pos.isin(P)],O[(O.who=='1')&O.pos.isin(P)],'h_m2','m2',2,B2,(A,S,Z)))
say('  home',fitcurve(Q[Q.who=='123'],O[O.who=='123'],'h_m4','m4',4,[-9,-.6,-.4,-.2,0,.2,.4,.6,9],(np.arange(-.6,1.6,.05),S,(0,))))
print('(b) rules put in by hand on the same plays: pitcher 1.0 spread .4; first base .45 spread .3; others .12 spread .2, first anyway .04; home .5 spread .6'); r=np.random.default_rng(9); e=r.normal(size=len(Q)); pa=Q.pos.map({1:1.,3:.45}).fillna(.12); ps=Q.pos.map({1:.4,3:.3}).fillna(.2); W=Q.copy(); W['first']=np.where((Q.m2+ps*e>pa)&((r.random(len(Q))>.04)|Q.pos.isin([1,3])),2,1); h=W.occ==7; W.loc[h,'first']=np.where((Q.m4+.6*e>.5)[h],4,W['first'][h])
for g,P in GR.items(): say('  '+g,fitcurve(W[(W.who=='1')&W.pos.isin(P)],O[(O.who=='1')&O.pos.isin(P)],'h_m2','m2',2,B2,(A,S,Z)))
say('  home',fitcurve(W[W.who=='123'],O[O.who=='123'],'h_m4','m4',4,[-9,-.6,-.4,-.2,0,.2,.4,.6,9],(np.arange(-.6,1.6,.05),S,(0,))))
print('(c) what else: second or first, first alone, second third short: change in log odds (error) for .1 s, or for yes, beside the seconds read at second (bent)')
for n,d in (('MLB',M),('ours',Q)):
    x=d[(d.who=='1')&d.pos.isin([4,5,6])&d.h_m2.notna()&d.vb.notna()&d.v1.notna()]; m=x.h_m2.values; X=np.column_stack([m,np.maximum(m-.3,0),np.maximum(m-.7,0),x.h_two2*10,x.h_m1*10,(x.v1-27)/1,x.outs,(x.inning>=7)&(x['diff'].abs()<=1),x.inning>=7]).astype(float); b,s,l=logit(X,(x['first']==2).values.astype(float)); print('  %-5s %d'%(n,len(x)),' '.join('%s %+.2f (%.2f)'%(k,b[i+4],s[i+4]) for i,k in enumerate(('relay','first','runner ft/s','one out','late close','late'))))
print('(d) home, bases full: beside the seconds read at home'); 
for n,d in (('MLB',M),('ours',Q)):
    x=d[(d.who=='123')&d.h_m4.notna()&d.vb.notna()]; X=np.column_stack([x.h_m4*10,x.h_two2.fillna(0)*10,x.h_m2.fillna(0)*10,x.pos==3,x.pos==5,x.pos==1,x.outs,(x.inning>=7)&(x['diff'].abs()<=1),x['diff'].abs()>=4]).astype(float); b,s,l=logit(X,(x['first']==4).values.astype(float),.05); print('  %-5s %d'%(n,len(x)),' '.join('%s %+.2f (%.2f)'%(k,b[i+1],s[i+1]) for i,k in enumerate(('home .1 s','relay','second','1B','3B','P','one out','late close','four runs apart'))))
