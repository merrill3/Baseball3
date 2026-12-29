# 7b2z part 3: the leans against each other and against the measures; raw, corrected, speed out, one season against another.   python3 -I -W ignore links.py > out/links.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lean import *; from meas import *; import lean
G={'grounder':'grounder','1to3':'hits','2toH':'hits','1toH':'hits','tag3':'tags','tag2':'tags','steal':'steal','mark':'mark'}; G5=['grounder','hits','tags','steal','mark']; N5=['grounder','extra base, hits','tagging up','steal','going mark']
X=['speed','age','xb','sbx','lead1','gain1','lead2','gain2','times']; LEAST={'grounder':8,'hits':15,'tags':8,'steal':40,'mark':30,'1toH':5,'tag3':5,'tag2':6,'1to3':10,'2toH':8}
def raw(t):
    n=t.nk; th=t.th(); M=np.full((n,n),np.nan); c=M.copy()
    for i in range(n):
        for j in range(n): m=(t.n[:,i]>=LEAST[t.kinds[i]])&(t.n[:,j]>=LEAST[t.kinds[j]])&(t.I[:,i]>.5)&(t.I[:,j]>.5); s=lambda k:t.U[:,k]/(t.I[:,k]+1); M[i,j]=np.corrcoef(s(i)[m],s(j)[m])[0,1]; c[i,j]=(1-M[i,j]**2)/m.sum()**.5
    return M,c
def years(t,c,e):
    """the error over the three seasons beside the drawn-again error; the larger"""
    y=np.array([link(*t.parts(mask=t.y==k))[1] for k in Y3]); return y,np.fmax(e,np.std(y,axis=0,ddof=1)/3**.5)
def withx(t,o,B,sp,x,other=False):
    """lean by lean, its corrected link with measure x"""
    v=o.reindex(pd.MultiIndex.from_arrays([t.w,t.y])); a=v[x].values.astype(float); W=t.wt(); th=t.th(); nW=t.who.max()+1; V=np.diag(link(*t.parts())[0]); tq=t.parts(); Vb=np.einsum('bii->bi',link(*tq,B)[2]); R0=[]; 
    s=v.speed.values; ok=np.isfinite(a)&(np.isfinite(s) if sp else True)
    if sp:
        z=s-27.5; D_=np.c_[np.ones(len(z)),z,z**2][ok]; a=a.copy(); w0=v.times.fillna(1).values[ok]; a[ok]-=D_@np.linalg.lstsq(D_*w0[:,None]**.5,a[ok]*w0**.5,rcond=None)[0]
    u=pd.Series(a).groupby([t.w,t.y]).first().unstack(); p=pd.concat([u[[q,q+1]].dropna().set_axis(['a','b'],axis=1) for q in (2024,2025)]); rel=1. if x=='age' else np.clip(p.corr().iloc[0,1],.05,1)
    for i in range(t.nk):
        w=W[:,i]*ok; A=np.where(ok,a,0); m=(w*A).sum()/w.sum(); A=np.where(ok,A-m,0)
        if not other: num=np.bincount(t.who,w*th[:,i]*A,nW); den=np.bincount(t.who,w,nW); sx=np.bincount(t.who,w*A*A,nW); f=lambda b:(b@num)/(b@den)/np.sqrt((b@sx)/(b@den)); r=f(np.ones(nW))/np.sqrt(max(V[i],1e-6)*rel); rb=f(B)/np.sqrt(np.clip(Vb[:,i],1e-6,None)*rel)
        else:   # the lean of one season with the measure of another
            e=ok*1.; sa=np.bincount(t.who,W[:,i]*th[:,i],nW); sb=np.bincount(t.who,W[:,i],nW); xa=np.bincount(t.who,e*A,nW); xb=np.bincount(t.who,e,nW); num=sa*xa-np.bincount(t.who,W[:,i]*th[:,i]*e*A,nW); den=sb*xb-np.bincount(t.who,W[:,i]*e,nW); xv=np.sqrt(max(rel,.05)*np.average(A[ok]**2,weights=W[:,i][ok])); q=t.parts(other=True); C=link(*q,B); r=(num.sum()/den.sum())/xv/np.sqrt(max(C[0][i,i],1e-6)); rb=(B@num)/(B@den)/xv/np.sqrt(np.clip(C[2][:,i,i],1e-6,None))
        ry=[(lambda k:(w[k]*th[k,i]*A[k]).sum()/w[k].sum()/np.sqrt((w[k]*A[k]**2).sum()/w[k].sum())/np.sqrt(max(V[i],1e-6)*rel))(t.y==y) for y in Y3] if not other else [np.nan]
        mm=ok&(t.n[:,i]>=LEAST[t.kinds[i]]); rr=np.corrcoef(t.U[mm,i]/(t.I[mm,i]+1),a[mm])[0,1]; R0.append((r,np.nanmax([np.nanstd(np.clip(rb,-2,2)),np.std(ry,ddof=1)/3**.5 if not other else 0]),rr,rel,ry))
    return R0
if __name__=='__main__':
    d=pd.read_pickle('/root/w/ex.pkl'); o=meas(); d5=d.assign(kind=d.kind.map(G)); lean.NM.update(zip(G5,N5))
    for nm,dd,kk,nn in (('FIVE LEANS (hits and tags each put together)',d5,G5,N5),('EACH PLAY',d,K,[NM[k] for k in K])):
        print('\n########## '+nm); T={p:R(dd,p,kinds=kk) for p in ('p','pv')}; B=boot(T['p'].who.max()+1); Bv=boot(T['pv'].who.max()+1)
        for p,b,h in (('p',B,'speed left in'),('pv',Bv,'speed taken out')):
            t=T[p]; M,E=raw(t); print('\nRAW, '+h+' (runner-seasons with a fair number of both)'); show(M,E,nn); C,c,_,cb=link(*t.parts(),b); y,e=years(t,c,err(cb)); print('CORRECTED for each one\'s noise, '+h); show(c,e,nn)
            if len(kk)==5: print('... each year alone: '+'; '.join('%s with %s %s'%(nn[i],nn[j],' '.join('%+.2f'%v for v in y[:,i,j])) for i in range(5) for j in range(i)))
            C,c,_,cb=link(*t.parts(other=True),b); print('CORRECTED, one season\'s lean with another season\'s, '+h); show(c,err(cb),nn)
        print('\nTHE MEASURES: corrected (error); raw in brackets after'); 
        for p,b,h in (('p',B,'speed left in'),('pv',Bv,'speed taken out')):
            print(' '+h+'\n  %-18s'%''+''.join('%-24s'%n for n in nn))
            for x in X:
                if p=='pv' and x=='speed': continue
                f=withx(T[p],o,b,p=='pv',x); print('  %-18s'%XN[x]+''.join('%-24s'%('-' if q[1]>.45 else '%+.2f (%.2f) [%+.2f]'%q[:3]) for q in f)+' steadiness %.2f'%f[0][3])
                if len(kk)==5: print('      years          '+''.join('%-24s'%' '.join('%+.2f'%z for z in q[4]) for q in f))
                if x in ('xb','sbx'): f=withx(T[p],o,b,p=='pv',x,True); print('  %-18s'%'  of another season'+''.join('%-24s'%('-' if q[1]>.45 else '%+.2f (%.2f)'%q[:2]) for q in f))
