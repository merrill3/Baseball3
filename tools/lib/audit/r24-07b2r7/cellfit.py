# 7b2r7 part 3c: the rule's numbers by counts: MLB's goes in cells, our own flies' exact seconds in the same cells.   python3 -W ignore cellfit.py > out/cellfit.txt
from behclock import *
rg=np.random.default_rng(5); MED=1.4; ER=.23
def ours_():
    o=ourrows(); L3=o[(o.frm==3)&o.occ.isin([6,7])]; B=o[(o.frm==2)&o.occ.isin([6,7])].merge(L3[['seed','play','true','end']].rename(columns={'true':'t4','end':'endl'}),on=['seed','play']); B=B[B.endl==4].reset_index(drop=True); B['far']=B.dist; return B
ED=[0,260,290,320,350,999]
def cell(d): return (d.pos.astype(int).values-7)*20+(np.digitize(d.far.values,ED[1:-1]))*4+d.outs.astype(int).values*2+(d.occ.astype(int).values==7)
def pr(d,p): 
    one=d.outs.values==1; ask=askof(d.outs.values)+p[0]+p[1]*(d.t4.values-MED)+p[2]*one; return cdf((d.true.values-ask)/ER)
def solve(D,cm,tm,x0=(-.3,.4,0.),it=30):   # D our flies; cm cells and tm goes of the plays to be told
    cd=cell(D); n=np.bincount(cd,minlength=60); N=np.bincount(cm,minlength=60); K=np.bincount(cm,tm,60); use=(n>=8)&(N>0)
    def ll(p): q=np.clip(np.bincount(cd,pr(D,p),60)/np.maximum(1,n),1e-3,1-1e-3); return (K*np.log(q)+(N-K)*np.log(1-q))*use,q
    p=np.array(x0,float); l,q=ll(p)
    for _ in range(it):
        J=np.column_stack([(ll(p+e)[1]-ll(p-e)[1])/2e-2 for e in np.eye(3)*1e-2]); W=use*N/(q*(1-q)); A=(J*W[:,None]).T@J; st=np.linalg.solve(A+1e-6*np.eye(3),(J*W[:,None]).T@((K/np.maximum(1,N)-q)*use)); f=1.
        while f>.02:
            l2,q2=ll(p+f*st)
            if l2.sum()>l.sum(): break
            f/=2
        else: break
        d=l2.sum()-l.sum(); p,l,q=p+f*st,l2,q2
        if d<1e-4: break
    z=(K/np.maximum(1,N)-q)/np.sqrt(q*(1-q)/np.maximum(1,N)); return p,np.sqrt(np.diag(np.linalg.inv(A))),q,N,K,z,use
sa=lambda n,p,e:'  %-26s a %+.3f (%.3f)  c %+.3f (%.3f)  one out %+.3f (%.3f)'%(n,p[0],e[0],p[1],e[1],p[2],e[2])
if __name__=='__main__':
    D=ours_(); print('our flies where the lead made it: %d'%len(D)); ok=True
    for pl in ((-.3,.5,-.2),(-.3,.2,0.),(0.,0.,0.)):
        P=[];E_=[]
        for i in range(8):
            k=rg.permutation(len(D)); h=D.iloc[k[:1832]].copy(); r_=D.iloc[k[len(D)//2:]]; t=(rg.random(len(h))<pr(h,pl))*1.; h['far']=h.far+rg.normal(0,24,len(h)); p,e,*_=solve(r_,cell(h),t); P.append(p); E_.append(e)
        P=np.array(P); m=P.mean(0); s=P.std(0,ddof=1)/8**.5; e=np.mean(E_,0); good=(np.abs(m-pl)<=2*np.maximum(s,e/8**.5)).all() and abs(m[1]-pl[1])<=.10; ok&=good; print('CONTROL planted %s: back '%(pl,)+' '.join('%+.3f (%.3f)'%z for z in zip(m,s))+' | one draw\'s error '+' '.join('%.3f'%v for v in e)+('  met' if good else '  NOT MET'))
    print('CONTROL '+('PASSES' if ok else 'FAILS'))
    if not ok: sys.exit()
    A=beh.R[~beh.R.off]; A=A[(A.lead=='made')&A.st.isin(['2nd & 3rd','full, from 2nd'])].assign(occ=lambda d:np.where(d.st=='2nd & 3rd',6,7)); A=A[A.far.notna()].reset_index(drop=True); p,e,q,N,K,z,u=solve(D,cell(A),A.go.values); print('\nMLB [%d]'%len(A)); print(sa('all',p,e))
    for y in (2024,2025,2026): a=A[A.y==y]; r=solve(D,cell(a),a.go.values); print(sa(str(y),r[0],r[1]))
    a=A[A.y<2026]; r=solve(D,cell(a),a.go.values); print(sa('2024-25',r[0],r[1])); a=A[A.y==2026]; g=D.assign(q=pr(D,r[0])); g=np.bincount(cell(D),g.q,60)/np.maximum(1,np.bincount(cell(D),minlength=60)); ca=cell(a); print('  2024-25 read on 2026: told %.1f, made %.1f of 100'%(100*g[ca].mean(),100*a.go.mean()))
    print('  chi %.0f on %d cells; over two errors: %d'%((z[u]**2).sum(),u.sum(),(np.abs(z[u])>2).sum())); ca=cell(A); w=q[ca]
    for n,ks in (('state',[('2nd & 3rd',A.occ==6),('full',A.occ==7)]),('outs',[('none',A.outs==0),('one',A.outs==1)]),('field',[('left',A.pos==7),('center',A.pos==8),('right',A.pos==9)]),('depth',[('%d-%d'%(a_,b_),(A.far>=a_)&(A.far<b_)) for a_,b_ in zip(ED[:-1],ED[1:])])): print('  %-6s '%n+' | '.join('%s made %.0f told %.0f (%.1f)'%(l,100*A.go[k].mean(),100*w[k.values].mean(),100*beh.er(A.go[k].mean(),k.sum())) for l,k in ks))
