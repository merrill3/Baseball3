import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from my import *
o=ours(); pk=pd.read_pickle(W+'/o749.pkl'); o['evp']=pk.ev.values; o=o[~o.high].reset_index(drop=True); o['lar']=np.round(o.la); E_=np.arange(-20,31,5)
for k in ('evp','ev'):
    q=o[(o[k]>=95)&(o.lar>=25)]; s=np.digitize(q.ad,E_); gl=(q.route<=2).values; foul=(q.route!=6).values
    print(k,'n',len(q),'| all',T([100*foul[s==i].mean() for i in range(12)]),'| glanced',T([100*gl[s==i].mean() for i in range(12)]),'| whole %.1f (%.1f) glanced %.1f lines %.1f caught in play %.1f'%(*ys_mean(100.*foul,q.y)[:2],100*gl.mean(),100*(foul&~gl).mean(),100*(foul&(q.route!=7).values).mean()))
    print('   glanced share by season',T([100*gl[(q.y==y).values].mean() for y in (631,632,633,634)]),'| glanced share by exit speed class 95-100,100-105,105+:',T([100*gl[((q[k]>=a)&(q[k]<b)).values].mean() for a,b in ((95,100),(100,105),(105,200))]),'| by launch 25-30,30-40,40-60,60+:',T([100*gl[((q.lar>=a)&(q.lar<b)).values].mean() for a,b in ((25,30),(30,40),(40,60),(60,95))]),'| by depth third',T([100*gl[(np.digitize(q.dep,[28,36])==j)].mean() for j in range(3)]))
