# Do walks go with the length or the width of a pitcher's misses? All MLB days, 2024 to 2026 (state.md 523a).   python3 -I slantwalk.py SLANT.pkl
import pandas as pd,numpy as np,glob,sys,os; from multiprocessing import Pool
def ev(p): d=pd.read_csv(p,sep='\t',usecols=['pitcher','events'],low_memory=False); d=d[d.events.notna()&(d.events!='')]; d['y']=int(os.path.basename(p)[8:12]); d['w']=d.events=='walk'; return d.groupby(['y','pitcher']).w.agg(['sum','size'])
if __name__=='__main__':
    with Pool(4) as P: W=pd.concat(P.map(ev,[p for y in (2024,2025,2026) for p in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)])).groupby(level=[0,1]).sum()
    M=pd.read_pickle(sys.argv[1]); M=M[M.n>=15]; r=[]
    for t in ('FF','SI','SL','CH'):
        q=M[M.t==t]; th=np.linalg.eigh(np.cov(q.a,q.v))[1]; k=[]
        for (y,p),g in q.groupby(['y','pitcher']):
            if len(g)>=250 and (y,p) in W.index and W.loc[(y,p),'size']>=150:
                C=np.cov(g.a,g.v); w=np.linalg.eigh(C)[0]**.5; w2=np.sqrt(np.diag(C)); b=W.loc[(y,p)]; k.append((w[1],w[0],w2[0],w2[1],b['sum']/b['size'],b['size'],len(g)))
        k=np.array(k); bb=k[:,4]; rel=1-np.mean(bb*(1-bb)/k[:,5])/bb.var(); f=lambda x,n: np.corrcoef(x,bb)[0,1]/np.sqrt(rel)/np.sqrt(max(.05,1-np.mean(x**2/2/n)/x.var())); X=np.c_[np.ones(len(k)),(k[:,0]-k[:,0].mean())/k[:,0].std(),(k[:,1]-k[:,1].mean())/k[:,1].std()]; c=np.linalg.lstsq(X,bb*100,rcond=None)[0]
        o=np.argsort(k[:,0]); f5=[bb[z].mean()*100 for z in np.array_split(o,5)]; o=np.argsort(k[:,1]); g5=[bb[z].mean()*100 for z in np.array_split(o,5)]
        print(t,'pitcher-years %d | walks with length %+.2f, width %+.2f (luck out) | together: a spread of length %+.2f points, of width %+.2f | walk %% by fifths of length %s, of width %s'%(len(k),f(k[:,0],k[:,6]),f(k[:,1],k[:,6]),c[1],c[2],' '.join('%.1f'%v for v in f5),' '.join('%.1f'%v for v in g5)))
