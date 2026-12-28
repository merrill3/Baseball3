# 7b2g1g part 3: a swing's speed against the hitter's own usual, with the place and the direction; MLB beside the bench by one reading. Hitter, kind-by-pair, count, side, height, gap held. TOUCHED, and ALL swings (misses too) as the guard against survivors.   python3 -W ignore speed.py POINT
import os; os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
PR=['RvR','RvL','LvL','LvR']; Q=[.1,.5,.9]
def reg(D,y,x,by):   # slope of y on x, held things out; errors by hitter
    H=pd.factorize(D[by])[0]; ce=(D.k*48+((~D.R)*2+(~D.same.astype(bool))*1)*12+D.balls.clip(0,3)*3+D.strikes.clip(0,2)).values; X=np.column_stack([D[x],D.ins,D.ins*D.same,D.ins*(D.k>2),D.z,D.z*(D.k>2),D.gap,D[y]]).astype(float)
    for g in (ce,H,ce): X=X-pd.DataFrame(X).groupby(g).transform('mean').values
    Y=X[:,-1]; X=X[:,:-1]; I=np.linalg.pinv(X.T@X); b=I@(X.T@Y); e=Y-X@b; U=np.zeros((H.max()+1,X.shape[1])); np.add.at(U,H,X*e[:,None]); return b[0],np.sqrt((I@(U.T@U)@I)[0,0]),np.corrcoef(X[:,0],Y)[0,1]
def show(D,l,by,sp):
    D=D[(D[sp]>=60)&D.front.between(-5,70)&D.ins.between(-1.5,1.5)].copy(); f=lambda m,y,x:'%+.3f (%.3f) r %+.2f'%reg(D[m],y,x,by); t=np.ones(len(D),bool); k=D.k.values; to=(D.c>0).values
    for n,m in (('all kinds, touched',to),('all kinds, ALL swings',t),('fastballs, touched',to&(k<2)),('fastballs, ALL',k<2),('slow, touched',to&(k>2)),('slow, ALL',k>2),('no strikes, touched',to&(D.strikes==0).values),('two strikes, touched',to&(D.strikes==2).values),('LvL, touched',to&(~D.R&D.same.astype(bool)).values)): print('  %-5s %-24s mph an inch of place %s | place an mph %s | direction an mph %s'%(l,n,f(m,sp,'front'),f(m,'front',sp),f(m&D.ad.notna().values,'ad',sp)))
    x=pd.cut(D.front,[-5,10,16,22,28,34,40,70]); b=D[sp]-D.groupby(by)[sp].transform('mean'); print('  %-5s speed against the usual by place (10 16 22 28 34 40): fastballs %s | slow %s'%(l,T(b[k<2].groupby(x[k<2]).mean(),'%+.1f'),T(b[k>2].groupby(x[k>2]).mean(),'%+.1f')))
d=swings(None,(2024,2025)); d=d[d.bat_speed>=50].reset_index(drop=True); d['same']=d.same.astype(bool); d['bh']=d.batter*2+d.R; write(d); e=told(d,run({**setup(json.load(open('out/door-%s.json'%sys.argv[1]))),'seed':1},'sp')); e['bh']=e.hid
print('## 2024-25'); show(d,'MLB','bh','bat_speed'); show(e,'ours','bh','bat')
d6=swings(None,(2026,)); d6=d6[d6.bat_speed>=50].reset_index(drop=True); d6['bh']=d6.batter*2+d6.R; print('## 2026'); show(d6,'MLB','bh','bat_speed')
print('## exit speed by pair: fair balls, MLB; the bench\'s less it (10 50 90, 95 up of 100) | bat speed MLB 10 50 90, less it | then the bench\'s swings weighted to MLB\'s bat speed in that pair; and to its place too')
def wq(x,w,q): o=np.argsort(x); c=np.cumsum(w[o])/w.sum(); return np.array([x[o][np.searchsorted(c,a)] for a in q])
pr=((~d.R)*2+(~d.same)*1).values
for lab,ks in (('all',range(6)),('fastballs',(0,1)),('slow',(3,4,5))):
    for p in range(4):
        g=(pr==p)&d.k.isin(ks).values; y=d[g&(d.c==2).values&d.launch_speed.notna().values&d.front.notna().values]; x=e[g&(e.c==2).values&e.ev.notna().values]; A=y.launch_speed.quantile(Q).values; B=y.bat_speed.quantile(Q).values
        def w(cols): 
            bx=[pd.cut(x[a],c,labels=False) for a,_,c in cols]; by=[pd.cut(y[b],c,labels=False) for _,b,c in cols]; kx=sum(b.fillna(-1)*(40**i) for i,b in enumerate(bx)); ky=sum(b.fillna(-1)*(40**i) for i,b in enumerate(by)); r=ky.value_counts(normalize=True)/kx.value_counts(normalize=True).clip(1e-9); return kx.map(r).fillna(0).values
        c1=('bat','bat_speed',np.r_[0,np.arange(58,86,2),120]); c2=('front','front',np.r_[-50,np.arange(8,56,6),120]); o=[]
        for W in (np.ones(len(x)),w([c1]),w([c1,c2])): v=x.ev.values; o.append('%s %+.1f'%(T(wq(v,W,Q)-A,'%+.1f'),100*((W*(v>=95)).sum()/W.sum()-(y.launch_speed>=95).mean())))
        print('  %-9s %s %s | %s | bat %s less %s | same bat %s | bat and place %s'%(lab,PR[p],T(A,'%.1f'),o[0],T(B,'%.1f'),T(x.bat.quantile(Q).values-B,'%+.1f'),o[1],o[2]))
b=d[d.c>=0]; ow=b.groupby(['bh']).bat_speed.transform('mean'); print('hitters\' own bat speed, MLB, swings\' mean by pair:',' '.join('%s %.2f (usual %.2f)'%(PR[p],b.bat_speed[pr==p].mean(),ow[pr==p].mean()) for p in range(4)))
