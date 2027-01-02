import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from my import *
m,info=mlb(); o=ours(); pk=pd.read_pickle(W+'/o749.pkl'); o['evp']=pk.ev.values; o=o[~o.high].reset_index(drop=True)
E_=np.arange(-20,31,5)
print('MLB fair: des says foul territory, of 100: %.2f ; |p|>45 std origin %.2f ; theirs %.2f ; both %.2f'%(100*m.fterr[m.fair].mean(),100*(m.p.abs()>45)[m.fair].mean(),100*(m.p2.abs()>45)[m.fair].mean(),100*((m.p.abs()>45)&m.fterr)[m.fair].mean()))
# sign check
f=m[m.fair&m.ad.notna()]
for R in (True,False): g=f[f.R==R]; print(' sign MLB R=%s: pulled (p>0) of 100 at ad>10: %.1f, ad<-10: %.1f'%(R,100*(g.p[g.ad>10]>0).mean(),100*(g.p[g.ad<-10]>0).mean()))
f=o[o.route==6]
for R in (True,False): g=f[f.R==R]; print(' sign ours R=%s: pulled at ad>10: %.1f, ad<-10: %.1f'%(R,100*(g.p[g.ad>10]>0).mean(),100*(g.p[g.ad<-10]>0).mean()))
def rows(q,foul,c,mlb_):
    s=np.digitize(q.ad,E_); return [ (cl_mean if mlb_ else ys_mean)(100.*foul[s==i],c[s==i]) for i in range(12)]
sh=lambda t,r:print('  %-30s'%t,' '.join('%5.1f(%.1f)'%(a,e) for a,e,n in r))
for bx,lo,hi,a,b in (('95 up, 25 up',95,999,25,91),('85 to 95, 10 to 25',85,95,10,25)):
    print('\n===',bx)
    for nm,need in (('need ad,ev,la only',['ad','ev','la']),('need all 9 (session)',['ad','aa','bs','ins','la','ev','dep','mph','z'])):
        q=m[m[need].notna().all(axis=1)]; q=q[(q.ev>=lo)&(q.ev<hi)&(q.la>=a)&(q.la<b)]; r=rows(q,(~q.fair).values,q.who.values,True); print(' MLB',nm,'n',len(q),'by step n',[x[2] for x in r]); sh('MLB foul',r); v,e,n=cl_mean(100.*~q.fair,q.who); print('   whole %.1f (%.1f); years %s'%(v,e,T([100*(~q.fair)[q.y==y].mean() for y in (2024,2025,2026)])))
        fc=(~q.fair)|q.fterr; sh('MLB foul + caught in foul terr',rows(q,fc.values,q.who.values,True)); print('   whole with caught-foul (des) %.1f; caught-foul share %.2f; by |p|>45 std %.2f theirs %.2f'%(100*fc.mean(),100*q.fterr.mean(),100*(q.fair&(q.p.abs()>45)).mean(),100*(q.fair&(q.p2.abs()>45)).mean()))
    # MLB fouls lacking ev/la: how many fouls at each ad step have no ev (untracked)
    f=m[~m.fair&m.ad.notna()]; s=np.digitize(f.ad,E_); print(' MLB fouls with no ev, of 100, by step:',T([100*f.ev[s==i].isna().mean() for i in range(12)]),'| n',[int((s==i).sum()) for i in range(12)])
    for k,nm in (('evp','paid'),('ev','as written (raw)')):
        q=o[(o[k]>=lo)&(o[k]<hi)&(o.la>=a)&(o.la<b)]; gl=(q.route<=2).values; foul=((q.route<6)|(q.route==7)).values; cau=(q.route==7).values
        print(' ours',nm,'n',len(q)); sh('all foul',rows(q,foul,q.y.values,False)); sh('glanced',rows(q,gl,q.y.values,False)); sh('lines',rows(q,foul&~gl,q.y.values,False)); g=q[~gl]; sh('lines of unglanced',rows(g,foul[~gl],g.y.values,False)); sh('lines of unglanced, caught in play',rows(g,(foul&~cau)[~gl],g.y.values,False))
        print('   whole: foul %.1f (%.1f) | glanced %.1f | lines %.1f | caught as in play %.1f | caught foul flies %.2f of 100'%(*ys_mean(100.*foul,q.y)[:2],100*gl.mean(),100*(foul&~gl).mean(),100*(foul&~cau).mean(),100*cau.mean()))
        print('   route counts',pd.Series(q.route.values).value_counts().sort_index().to_dict())
