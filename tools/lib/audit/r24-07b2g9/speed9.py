# 7b2g9 part 4: the pitch's speed at one swing shape. Like for like inside cells of height, side, depth, pointing, climb and tilt; the collision's own balls read the same way beside.   python -I -W ignore speed9.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib9 import *; from model9 import donors,cellp; from multiprocessing import Pool

def cells(q):
    k=np.zeros(len(q),int)
    for c,b in (('z',[1.7,2.1,2.5,2.9,3.3]),('ins',[-.6,-.2,.2,.5]),('front',[20,26,31,36,41]),('ad',[-10,0,7,14,22]),('aa',[3,9,15]),('h',[27,31,35,39])): k=k*(len(b)+1)+np.digitize(q[c],b)
    return k
def wq(v,w,q): i=np.argsort(v); c=(np.cumsum(w[i])-.5*w[i])/w.sum(); return np.interp(q,c,v[i])
def pair(q,k,ex,la,A,B):   # A against B in the cells both have; each cell weighs n1 n2/(n1+n2)
    m=int(k.max())+1; a,b=np.bincount(k[A],minlength=m),np.bincount(k[B],minlength=m); w=np.where((a>0)&(b>0),a*b/np.maximum(a+b,1),0.); wa,wb=(w/np.maximum(a,1))[k[A]],(w/np.maximum(b,1))[k[B]]; o=[]
    for s,W in ((A,wa),(B,wb)): e=ex[s]; f=lambda c:100*np.average(c,weights=W); nr=e>-15; o.append([f(e>0),f(e>5),f(nr),100*np.average((e>5)[nr],weights=W[nr]),*wq(la[s],W,[.95,.99]),*wq(e,W,[.95,.99]),np.average(q.vbp.values[s],weights=W),np.average(q.h.values[s],weights=W),np.average(q.ad.values[s],weights=W)])
    return np.array(o),(a*(w>0)).sum(),(b*(w>0)).sum()
def slopes(q,k,ex,s):   # among undercut balls (launch 30 up), inside cells: ex on the pitch's speed along the ground and down
    g=k[s]; X=np.column_stack([(q.vbp*np.cos(q.down*RAD)).values[s],(q.vbp*np.sin(q.down*RAD)).values[s]]); y=ex[s]; n=np.bincount(g); f=lambda v:v-(np.bincount(g,v)/np.maximum(n,1))[g]; X=np.column_stack([f(x) for x in X.T]); y=f(y); return np.linalg.lstsq(X,y,rcond=None)[0]
def mod(a):   # the collision's launches: every swing takes the place of a ball like it and of its own kind and speed
    q,bk,fl,sd=a; r=np.random.default_rng(sd); kw=dict(bk=bk); 
    if fl: kw['flat']=np.full(len(q),fl)
    x=solve9(q,q.la.values+r.uniform(-.5,.5,len(q)),**kw)[1]; g=cellp(q)*9+np.digitize(q.vbp,[74,78,82,86]); return np.round(run9(q,x[donors(g,r)],**kw)[0]),solve9(q,q.la.values,**dict(kw,bk=.714))[2]
if __name__=='__main__':
    D=swings(); D=D[D.la.notna()&D.ev.notna()&(D.haa.abs()<12)].reset_index(drop=True); parts=np.array_split(np.random.default_rng(1).permutation(len(D)),4)
    M=[('MLB',D.la.values)]
    with Pool(4) as P:
        for n,bk,fl in (('collision, .714 kept',.714,0.),('collision, nothing kept, 8 flatter',0.,8.)):
            R=P.map(mod,[(D.iloc[p].reset_index(drop=True),bk,fl,5) for p in parts]); la,pk=np.zeros(len(D)),np.zeros(len(D))
            for p,(a,b) in zip(parts,R): la[p]=a; pk[p]=b
            M.append((n,la)); 
            if bk==.714 and not fl: PK=pk
    k=np.unique(cells(D),return_inverse=True)[1]; fast=(D.kind=='1 four').values&(D.v>=95).values; slow=D.kind.isin(KN[3:]).values&D.v.between(78,83).values
    print('fast = four-seamers 95 up, slow = breaking and off-speed 78 to 83; launch written. Each pair fast ; slow'); print('over 0 | over 5 | within 15 under the ceiling or over | of those, over 5 | launch at 95 99 | launch less the ceiling at 95 99')
    for n,la in M:
        ex=la-D.ceil.values; a,na,nb=pair(D,k,ex,la,fast,slow); by=np.array([pair(D,k,ex,la,fast&(D.yr==y).values,slow&(D.yr==y).values)[0] for y in Y]); d=by[:,0]-by[:,1]
        print('  %-36s'%n,' | '.join(T(a[:,i],'%.1f') for i in range(4)),'|',T(a[0,4:6]),';',T(a[1,4:6]),'|',T(a[0,6:8],'%+.1f'),';',T(a[1,6:8],'%+.1f'),'|| fast less slow by year: over 5 %s (%.2f), of the near ones %s (%.1f), 99th less ceiling %s (%.1f)'%(T(d[:,1],'%+.2f'),se3(d[:,1]),T(d[:,3],'%+.1f'),se3(d[:,3]),T(d[:,7],'%+.1f'),se3(d[:,7])))
        if n=='MLB': print('     balls in shared cells: fast %d, slow %d; left unlike in them, fast ; slow: speed at the plate %s, tilt %s, pointing %s'%(na,nb,*(T(a[:,i]) for i in (8,9,10))))
        for l,g in (('pointing past 7 to the pull side',D.ad.values>7),('pointing the other way',D.ad.values<0)): b=[pair(D,k,ex,la,fast&g&j,slow&g&j)[0] for j in [(D.yr==y).values for y in Y]]; b=np.array(b); d=b[:,0]-b[:,1]; print('       %-34s over 5 %s ; %s, by year %s | of the near ones %s ; %s | 99th less ceiling, fast less slow %s'%(l,T(b[:,0,1].mean()),T(b[:,1,1].mean()),T(d[:,1],'%+.2f'),T(b[:,0,3].mean()),T(b[:,1,3].mean()),T(d[:,7],'%+.1f')))
        s=(D.la.values>30) if n=='MLB' else la>30; S=np.array([slopes(D,k,ex,s&(D.yr==y).values) for y in Y]); print('       launch 30 up, inside cells, degrees of (launch less ceiling) for a mph of the pitch: along the ground %s (%.3f), downward %s (%.3f)'%(T(S[:,0],'%+.3f'),se3(S[:,0]),T(S[:,1],'%+.3f'),se3(S[:,1])))
    lift=PK-D.ceil.values; b=np.digitize(lift,np.quantile(lift,np.arange(.1,1,.1))); print('### the sharpest read: how far past its ceiling the collision (.714) could send a ball on that very swing and pitch, tenths of swings: %s'%T([lift[b==i].mean() for i in range(10)],'%+.1f'))
    for n,la in M: ex=la-D.ceil.values; q=lambda z,j:np.array([np.quantile(ex[(b==i)&j],z) for i in range(10)]); al=np.ones(len(D),bool); xm=[lift[b==i].mean() for i in range(10)]; hi=[np.quantile(ex[(b==i)&(ex>-15)],.9) for i in range(10)]; print('  %-36s launch less ceiling, 99.5th: %s; slope on it (last seven) by year %s | over 5, of 100: %s | of the near ones %s'%(n,T(q(.995,al),'%+.0f'),T([np.polyfit(xm[3:],q(.995,(D.yr==y).values)[3:],1)[0] for y in Y],'%.2f'),T([100*(ex[b==i]>5).mean() for i in range(10)]),T([100*(ex[(b==i)&(ex>-15)]>5).mean() for i in range(10)],'%.0f')))
