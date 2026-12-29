# 7b2z part 4: one factor or several; and part 3's shape: fifths by one lean, the others' means.   python3 -I -W ignore factor.py > out/factor.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from links import *
G4={**G,'mark':'steal'}; Q=['grounder','hits','tags','steal']; NQ=['grounder','hits','tagging up','steal and mark']
def one(c,w,k=1,it=400):
    """least squares, each link by what is known of it: c about L L' off the diagonal; no lean more than wholly its factor"""
    n=len(c); L=np.full((n,k),.5); L[:,1:]=np.linspace(-.3,.3,n)[:,None] if k>1 else L[:,1:]
    for _ in range(it):
        for i in range(n):
            j=np.arange(n)!=i; A=L[j]; ww=w[i,j]; L[i]=np.linalg.solve(A.T@(A*ww[:,None])+1e-6*np.eye(k),A.T@(ww*c[i,j])); s=(L[i]**2).sum(); 
            if s>1: L[i]/=s**.5
    return L
def fit(c,e): w=1/np.maximum(e,.03)**2; np.fill_diagonal(w,0); L=one(c,w); o=np.triu_indices(len(c),1); res=c-L@L.T; return L[:,0],1-(w[o]*res[o]**2).sum()/(w[o]*c[o]**2).sum(),(w[o]*res[o]**2).sum(),res
if __name__=='__main__':
    d=pd.read_pickle('/root/w/ex.pkl'); lean.NM.update(zip(Q,NQ))
    for nm,dd,kk,nn in (('FOUR LEANS (the going mark is the steal seen another way, so the two are one)',d.assign(kind=d.kind.map(G4)),Q,NQ),('EACH PLAY (the tag from third can\'t be read)',d,['grounder','1to3','2toH','1toH','tag2','steal'],['grounder','first to third','second to home','first to home','tag from second','steal'])):
        print('\n#### '+nm)
        for p,h in (('p','speed left in'),('pv','speed taken out')):
            t=R(dd,p,kinds=kk); B=boot(t.who.max()+1,400); nl=len(kk)
            for ot in (False,True):
                C,c,Cb,cb=link(*t.parts(other=ot),B); e=np.nanstd(np.clip(cb,-1.5,1.5),axis=0); c=np.clip(c,-1.2,1.2); L,s,x2,res=fit(c,e); Z=[fit(np.clip(q,-1.2,1.2),e) for q in cb]; Lb=np.array([z[0] for z in Z]); sb=np.array([z[1] for z in Z]); df=nl*(nl-1)//2-nl
                ev=np.linalg.eigvalsh(c-np.diag(np.diag(c))+np.diag(L**2))[::-1]; eb=[]
                for q,z in zip(cb,Z): v=np.linalg.eigvalsh(np.clip(q,-1.2,1.2)*(1-np.eye(nl))+np.diag(z[0]**2)); eb.append(v[-1]/v[v>0].sum())
                print(' '+h+(', one season with another' if ot else ', same season')+': on the factor '+', '.join('%s %.2f (%.2f)'%(n,a,b) for n,a,b in zip(nn,L,Lb.std(0)))+'\n     of each lean\'s own difference, the factor\'s share: '+' '.join('%.0f'%(100*a*a) for a in L)+' of 100 | of what is shared, one factor carries %.0f of 100 (10th to 90th %.0f to %.0f) | misfit %.1f on %d free | of the links\' size it explains %.0f'%(100*ev[0]/ev[ev>0].sum(),*(100*np.percentile(eb,[10,90])),x2,df,100*s))
                print('     left over, over two errors: '+(', '.join('%s with %s %+.2f (%.2f)'%(nn[i],nn[j],res[i,j],e[i,j]) for i in range(nl) for j in range(i) if abs(res[i,j])>2*e[i,j]) or 'none'))
    # fifths
    print('\n#### FIFTHS: runner-seasons cut in five by one lean (pulled toward the middle by what is known of it); what the others do, tries less expected of 100 chances, on other plays; (error)')
    o=meas()
    for p,h in (('p','speed left in'),('pv','speed taken out')):
        dd=d.assign(kind=d.kind.map(G)); t=R(dd,p,kinds=G5); W=np.stack([t.go-t.ex],0)[0]; V=np.diag(link(*t.parts())[0]); v=o.reindex(pd.MultiIndex.from_arrays([t.w,t.y])); z=v.speed-27.5
        for i,k in enumerate(G5[:4]):
            m=t.n[:,i]>=LEAST[k]; th=t.U[:,i]/(t.I[:,i]+1/V[i]); c=np.quantile(th[m],np.linspace(0,1,6)); f=np.where(m,np.clip(np.digitize(th,c)-1,0,4),-1); print('\n %s, cut by: %s (%d runner-seasons)'%(h,N5[i],m.sum()))
            for a in range(5):
                q=f==a; s=[]
                for j in range(5): n=t.n[q,j].sum(); s.append('%+5.1f (%.1f)'%(100*W[q,j].sum()/n,100*np.sqrt((W[q,j]**2).sum())/n))
                print('   fifth %d  '%(a+1)+' '.join('%s %-13s'%(b,x) for b,x in zip(['grounder','hits','tags','steal','mark'],s))+' | speed %.1f age %.1f extra-base runs a chance %+.3f lead %.1f'%(v.speed[q].mean(),v.age[q].mean(),v.xb[q].mean(),v.lead1[q].mean()))
