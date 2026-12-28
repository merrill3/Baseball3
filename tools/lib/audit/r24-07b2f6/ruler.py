# 7b2f6d (579): the reach gate, and third short second feet by feet, on one ruler for both: feet aside = Savant's own distance (1 ft steps) x the angle he ran, the angle from the cells but held inside Savant's own side; ours is put through the very same steps (its point and start on the 15 ft cells, its exact distance rounded, its side by own.py's cuts).   python3 -W ignore ruler.py ARM-3 [YEARS=2026]
from own import *; import multiprocessing as mp; from scipy.optimize import minimize,minimize_scalar
def put(d,X,ft,way,j):   # X: cells' middles
    d=d.copy(); q=np.random.default_rng(500+j); X=[np.asarray(v,float)+q.uniform(-7.5,7.5,len(d)) for v in X]; ds,dp=np.arctan2(X[0],X[1]),np.arctan2(X[2],X[3]); deep,pdd=np.hypot(X[0],X[1]),np.hypot(X[2],X[3])
    d['cells']=deep*np.sin(dp-ds); u=np.degrees(np.arctan2(X[2]-X[0],X[3]-X[1])-np.arctan2(-X[0],-X[1])); u=(u+180)%360-180; way=np.asarray(way); lat=np.char.startswith(way.astype(str),'Lat'); s=np.where(way=='Lateral-1B',-1.,1.)
    u=np.where(lat,s*np.clip(np.where(np.sign(u)==s,np.abs(u),CUT[0]+ (CUT[1]-CUT[0])*q.random(len(d))),*CUT),np.where(np.abs(u)<=CUT[0],u,np.sign(u)*CUT[0])); d['own']=-np.asarray(ft,float)*np.sin(np.radians(u))*np.clip(deep/pdd,.8,1.4); d['ds']=np.degrees(ds); d['deep']=deep; return d
def mlb(j,y=YR): a=pd.read_pickle('/root/w/oaa.pkl'); a=a[a.y.isin(y)&(a.way!='Back')&a.ft.notna()].copy(); a['R']=a.side=='R'; a['out']=(a.out==1)*1.; return put(a,[a.sx+7,a.sy-6.5,a.ix+7,a.iy-6.5],a.ft,a.way,j)
def our(g,j): d=put(g,[GX(g.sx_),GY(g.sy_),GX(g.ix_),GY(g.iy_)],np.round(g.ft),g.way,j); d['true']=np.hypot(g.sx_,g.sy_)*np.sin(np.arctan2(g.ix_,g.iy_)-np.arctan2(g.sx_,g.sy_)); d['out']=d.out*1.; return d
def cellsof(d,c): return [((lambda g:((100*g.mean()).reindex(range(11)),g.size().reindex(range(11)).fillna(0)))(d[(d.pos==p)&(d.ev>=e[0])&(d.ev<e[1])].groupby(pd.cut(d[(d.pos==p)&(d.ev>=e[0])&(d.ev<e[1])][c],F,labels=False)).out)) for p in (5,6,4) for e in MPH]
def past(A,B): return [np.where((a[1]>=50)&(b[1]>=50),b[0]-a[0],np.nan) for a,b in zip(A,B)]
def job(j):
    r={}; m=mlb(j); r['mlb']=m[['pos','ev','cells','own','out']]
    for n,g in G_.items():
        o=our(g,j); nb=o[o.way!='Back']
        r[n]={'the gate as it is':past(cellsof(m,'cells'),cellsof(o,'cells')),'... without our "Back" plays':past(cellsof(m,'cells'),cellsof(nb,'cells')),'on Savant\'s own distance and side, both alike':past(cellsof(m,'own'),cellsof(nb,'own')),'... if ours alone were read exactly':past(cellsof(m,'own'),cellsof(nb,'true'))}
    if j==1:
        o=our(G_['by direction'],1); e=o[(o.ev>=85)&(o.way!='Back')&~o.thru]; r['err']={c:f5(np.percentile((e[c]-e.true),[5,25,50,75,95]),'%+5.1f') for c in ('cells','own')}; r['back']=(o[o.ev>=90].way=='Back').mean()
    for a,b in (((2024,),(2025,)),((2026,),(2024,2025))): x,y=mlb(j,a),mlb(j+50,b); r[(a,b)]=[sum((np.abs(v)>8).sum() for v in past(cellsof(y,c),cellsof(x,c))) for c in ('cells','own')]
    return r
G_={'by direction':oursown(ARM[0]),'to the nearest':oursown(ARM[0],near=True)}
if __name__=='__main__':
    with mp.Pool(4) as P: R=P.map(job,range(1,11),chunksize=1)
    print(YR,'feet aside less the true feet, our own men, balls had, 85 up (5 25 50 75 95): the cells %s | Savant\'s distance and side %s | our balls at 90 up Savant would call Back: %.1f of 100'%(R[0]['err']['cells'],R[0]['err']['own'],100*R[0]['back']))
    for k in (((2024,),(2025,)),((2026,),(2024,2025))): print('  MLB %s against MLB %s, cells past 8 of 66: on the cells %.1f, on Savant\'s own %.1f'%(*k,*np.mean([r[k] for r in R],0)))
    for n in G_:
        for t in R[0][n]:
            Z=[sum(int((np.abs(v)>8).sum()) for v in r[n][t]) for r in R]; print('  our balls through charged %-14s %-46s past 8 of 66: %.1f (%d to %d)'%(n,t,np.mean(Z),min(Z),max(Z)))
        for t in ('the gate as it is','on Savant\'s own distance and side, both alike'):
            V=np.nanmean(np.array([r[n][t] for r in R]),0); print('     %s, ours less MLB, outs of 100, feet -25 to 25'%t); [print('        %s %d up %s'%(PN[p],e[0],s4(V[k],'%+4.0f'))) for k,(p,e) in enumerate((p,e) for p in (5,6,4) for e in MPH)]
