import numpy as np,pandas as pd
d=pd.read_pickle('/tmp/claude-0/s/436410762147/scratchpad/v35/check1/all.pkl')
CUT=[17.8,24.0,28.4,32.9,39.6]
d['trk']=d.ev.notna()&d.la.notna(); d['bt']=d.bs.notna()&d.aa.notna()&d.ad.notna()&d.dep.notna()
d['b']=np.where(d.dep.notna(),np.digitize(d.dep.fillna(0),CUT)+1,0); d['hard']=(d.ev>=95)*1.; d['turn']=d.aa-d.la; d['dir']=-d.ad
def cse(y,g):
    y=np.asarray(y,float); n=len(y)
    if n<2: return np.nan,np.nan,n
    p=y.mean(); u,i=np.unique(g,return_inverse=True); r=np.bincount(i,y-p); G=len(u); return p,np.sqrt(G/(G-1)*(r**2).sum())/n,n
def s(y,g): p,e,n=cse(y,g); return '%.1f (%.1f) n=%d'%(100*p,100*e,n)
def ols(X,y,g):
    X=np.column_stack([np.ones(len(y))]+list(X)); b=np.linalg.lstsq(X,y,rcond=None)[0]; r=y-X@b; XtXi=np.linalg.inv(X.T@X)
    u,i=np.unique(g,return_inverse=True); S=np.zeros((len(u),X.shape[1])); np.add.at(S,i,X*r[:,None]); V=XtXi@(S.T@S)@XtXi; return b,np.sqrt(np.diag(V))
def dem(v,k): return v-pd.Series(v).groupby(k).transform('mean').values
print('counts fair/foul',(~d.foul).sum(),d.foul.sum(),' fouls no speed %.1f'%(100*(~d.trk[d.foul]).mean()),' fair no speed %.1f'%(100*(~d.trk[~d.foul]).mean()))
# imputed-looking fair values: share of fair tracked balls in the 15 most common exact (ev,la) pairs
f=d[~d.foul&d.trk]; vc=f.groupby(['ev','la']).size().sort_values(ascending=False)
print('fair: top 15 exact (ev,la) pairs hold %.2f%% of tracked fair; counts'%(100*vc.head(15).sum()/len(f)),vc.head(15).values.tolist(),' their ev>=95:',int((vc.head(15).index.get_level_values(0)>=95).sum()))
t=d[d.trk&d.bt]
print('\nA. hard share by band, fair / foul / both; launch groups')
for lo,hi,nm in ((-99,10,'under 10'),(10,25,'10-25'),(25,99,'25 up'),(-99,99,'all')):
    for b in (4,5,6):
        q=t[(t.b==b)&(t.la>=lo)&(t.la<hi)]; a=q[~q.foul]; c=q[q.foul]
        print(nm,'band',b,'| fair',s(a.hard,a.who),'| foul',s(c.hard,c.who),'| both',s(q.hard,q.who))
print('foul launch mix band 4 under 10: share la<-20: %.2f ; band 6: %.2f ; fair band4 under10 la<-20: %.2f'%tuple((x.la<-20).mean() for x in (t[t.foul&(t.b==4)&(t.la<10)],t[t.foul&(t.b==6)&(t.la<10)],t[~t.foul&(t.b==4)&(t.la<10)])))
# foul share of all touched by band (tracked+bt), and untracked rate by band among fouls with bat tracking
for b in range(1,7):
    q=d[d.bt&(d.b==b)]; fo=q[q.foul]
    print('band',b,'fouls of touched %.1f'%(100*q.foul.mean()),'| fouls untracked %.1f'%(100*(~fo.trk).mean()),'| fair untracked %.1f'%(100*(~q[~q.foul].trk).mean()))
# sign check
ff=t[~t.foul&t.hx.notna()].copy(); sp=np.degrees(np.arctan2(ff.hx-126,205-ff.hy)); pull=np.where(ff.R,-sp,sp)
print('\nB. sign: corr(dir=-attack_direction, pull spray) R %.2f L %.2f'%(np.corrcoef(ff.dir[ff.R],pull[ff.R.values])[0,1],np.corrcoef(ff.dir[~ff.R],pull[~ff.R.values])[0,1]))
h=t[(t.ev>=95)&(t.la>=25)].copy(); print('hard air n',len(h),'foul',s(h.foul*1.,h.who))
ed=[-99,-20,-15,-10,-5,0,5,10,15,20,25,30,99]; h['db']=np.digitize(h.dir,ed)
print('foul share by dir bin',[ '%s:%.0f(n%d)'%(ed[k-1],100*g.foul.mean(),len(g)) for k,g in h.groupby('db')])
for nm,m in (('pull >10',h.dir>10),('opp <-5',h.dir<-5),('mid -5..10',(h.dir>=-5)&(h.dir<=10))):
    q=h[m]; k=np.floor(q.dir).values; y=dem(q.foul.values*1.,k)
    b1,e1=ols([dem(q.turn.values,k)],y,q.who.values); b2,e2=ols([dem(q.aa.values,k),dem(q.la.values,k)],y,q.who.values)
    k5=np.floor(q.dir/5).values; b3,e3=ols([dem(q.turn.values,k5)],dem(q.foul.values*1.,k5),q.who.values)
    b4,e4=ols([dem(q.dir.values,k),dem(q.aa.values,k),dem(q.la.values,k),dem(q.dep.values,k),dem(q.bs.values,k)],y,q.who.values)
    print(nm,'n',len(q),'| per 10 deg turn, 5-deg dir bins %.1f (%.1f) | 1-deg bins %.1f (%.1f) | 1-deg: attack angle %.1f (%.1f), launch %.1f (%.1f) | +dir,depth,bat speed held: aa %.1f (%.1f) la %.1f (%.1f) depth/in %.2f (%.2f)'%(1000*b3[1],1000*e3[1],1000*b1[1],1000*e1[1],1000*b2[1],1000*e2[1],1000*b2[2],1000*e2[2],1000*b4[2],1000*e4[2],1000*b4[3],1000*e4[3],100*b4[4],100*e4[4]))
# untracked bound in the middle directions
fo=d[d.foul&d.bt]; mid=fo[(fo.dir>=-5)&(fo.dir<=10)]; mt=mid[mid.trk]
ha=(mt.ev>=95)&(mt.la>=25)
print('\nmid-direction fouls with bat tracking: tracked',len(mt),'untracked',int((~mid.trk).sum()),'| tracked hard-air',int(ha.sum()),'= %.2f%%'%(100*ha.mean()),'| tracked mid fouls: 95+ %.1f%%, la>=25 %.1f%%, la>=50 %.1f%%'%(100*(mt.ev>=95).mean(),100*(mt.la>=25).mean(),100*(mt.la>=50).mean()))
hm=h[(h.dir>=-5)&(h.dir<=10)]; nu=int((~mid.trk).sum())
for k in (1,3,10): print(' untracked hard-air at %dx tracked rate: mid-direction foul share becomes %.1f%%'%(k,100*(hm.foul.sum()+k*ha.mean()*nu)/(len(hm)+k*ha.mean()*nu)))
print(' all untracked mid fouls hard-air: %.1f%%'%(100*(hm.foul.sum()+nu)/(len(hm)+nu)))
# untracked vs tracked fouls: bat-side look
fa=d[d.foul&d.bt]
for nm,q in (('tracked',fa[fa.trk]),('untracked',fa[~fa.trk])): print(nm,'fouls: n',len(q),'bat speed %.1f'%q.bs.mean(),'|dir|>20 share %.2f'%(np.abs(q.dir)>20).mean(),'mid-dir share %.2f'%((q.dir>=-5)&(q.dir<=10)).mean(),'depth %.1f'%q.dep.mean(),'attack angle %.1f'%q.aa.mean())
# mid-direction, by launch band: foul share of hard balls (95+) incl. la 25-35,35-45,45+
for lo,hi in ((25,35),(35,45),(45,90)):
    q=hm[(hm.la>=lo)&(hm.la<hi)]; print(' mid dir hard, launch',lo,hi,'foul',s(q.foul*1.,q.who))
