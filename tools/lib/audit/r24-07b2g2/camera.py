# 7b2g2 parts 3 and 5: how big is Savant's error in the bat's direction? The ball says: a hard low ball's direction against the bat's, MLB's slope and scatter; m9's seasons read with 0 to 3.8 degrees of error (3.8 is the bench's and the gates').   python3 -W ignore camera.py [2026]
from g2 import *; M=real(); fx=pd.read_pickle('/root/w/g2-low.pkl'); M=M[M.c==2].merge(fx[fx.how<2][['game_pk','at_bat_number','q']],on=['game_pk','at_bat_number']); M['land']=M.q*np.where(M.R,-1,1); X=played('m9'); rg=np.random.default_rng(4)
def f(x): x=x[(x.c==2)&(x.la<10)&(x.ev>=85)&(x.land.abs()<=45)&(x.bat>=50)&x.ad.notna()&x.aa.notna()]; u=x.la-x.aa; D=np.c_[np.ones(len(x)),x.ad,np.minimum(u,0),np.maximum(u,0),x.ins,x.R]; b=np.linalg.lstsq(D,x.land,rcond=None)[0]; e=(x.land-D@b); return 'land for a degree of the bat %.3f; left over sd %.2f, 10 90 %+.1f %+.1f; bat\'s own sd %.2f; n %d'%(b[1],e.std(),*e.quantile([.1,.9]),x.ad.std(),len(x))
print('  MLB          '+f(M))
for s in (0,1.5,2,2.5,3,3.8,4.5): X['ad']=X.adt+rg.normal(0,s,len(X)); print('  m9, error %.1f '%s+f(X))
t=lambda D:D[(D.c>0)&(D.bat>=50)&D.ad.notna()].groupby(['t','pr']).ad.quantile([.1,.9]).unstack()
m=real(); m=t(m)
for s in (0,1.5,2.5,3.8): X['ad']=X.adt+rg.normal(0,s,len(X)); g=t(X).reindex(m.index)-m; print('  error %.1f: 10th and 90th less MLB, mean over the 32 cells %+.2f %+.2f'%(s,*g.mean().values))
# the rule itself (SWING.steer, fitted in 534 on written directions): MLB's written against put right, and by speed kept
N=real(); fx=pd.read_pickle('/root/w/g2-low.pkl'); N=N[N.c==2].merge(fx[['game_pk','at_bat_number','q','p','how','pos','hit']].rename(columns={'p':'wr'}),on=['game_pk','at_bat_number']); s=np.where(N.R,-1,1); X['ad']=X.adt
for lab,l,o in (('put right, all','q',N.how>=0),('put right, joined alone (how 1)','q',N.how==1),('written, the same balls','wr',N.how==1),('written, all','wr',N.how>=0),('hits an outfielder has (written; no mark)','wr',(N.pos>=7)),('infielders\' balls, put right','q',(N.pos.between(3,6)))): print('  MLB %-42s %s'%(lab,f(N[o].assign(land=N[o][l]*s[o.values]))))
print('  by exit speed 85 90 95 100 105 up, left over sd: MLB joined | m9 no error')
for a,b in ((85,90),(90,95),(95,100),(100,105),(105,125)): g=lambda x:f(x[x.ev.between(a,b)]).split(';')[1].split(',')[0][-5:]; print('   %d: %s | %s'%(a,g(N[N.how.isin((0,1))].assign(land=lambda x:x.q*np.where(x.R,-1,1))),g(X)))
