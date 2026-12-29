# 7b2z: speed taken out again, its own noise with it: the partial link from the corrected numbers. And the burst.   python3 -I -W ignore partial.py > out/partial.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from links import *; from factor import fit,G4,Q,NQ
def vec(t,a,B,V,Vb):
    """raw link of each lean with a measure (its own noise not yet out), drawn-again copies"""
    W=t.wt(); th=t.th(); nW=t.who.max()+1; ok=np.isfinite(a); A0=np.where(ok,a,0); r=[]; rb=[]
    for i in range(t.nk): w=W[:,i]*ok; m=(w*A0).sum()/w.sum(); A=np.where(ok,A0-m,0); n,d,s=[np.bincount(t.who,x,nW) for x in (w*th[:,i]*A,w,w*A*A)]; f=lambda b:(b@n)/(b@d)/np.sqrt((b@s)/(b@d)); r.append(f(np.ones(nW))/V[i]**.5); rb.append(f(B)/np.clip(Vb[:,i],1e-6,None)**.5)
    return np.array(r),np.array(rb).T
if __name__=='__main__':
    o=meas(); u=o.speed.unstack(); r1=np.mean([u[[y,y+1]].dropna().corr().iloc[0,1] for y in (2024,2025)]); z=u.dropna(); q=z.corr().values; r2=q[0,2]; rel=q[0,1]*q[1,2]/q[0,2]; print('sprint speed: one season apart %.3f (all), of the %d men with all three: one apart %.3f %.3f, two apart %.3f -> a season\'s figure is %.3f true (the rest its own noise)'%(r1,len(z),q[0,1],q[1,2],r2,rel))
    S=pd.concat([pd.read_csv('/root/w/lb/split-%d.csv'%y,encoding='utf-8-sig').assign(y=y) for y in (2024,2025,2026)]).rename(columns={'player_id':'who'}).drop_duplicates(['who','y']).set_index(['who','y']); c=[x for x in S.columns if '030' in x][0]; b=-pd.to_numeric(S[c],errors='coerce'); o['burst']=b; j=o[['speed','burst']].dropna(); o['burst']=o.burst-np.polyval(np.polyfit(j.speed,j.burst,1),o.speed); ub=o.burst.unstack(); rb1=np.mean([ub[[y,y+1]].dropna().corr().iloc[0,1] for y in (2024,2025)]); print('burst over the first 30 ft (column %s), sprint speed out: known %d, steadiness %.2f, with speed before %.2f'%(c,o.burst.notna().sum(),rb1,j.corr().iloc[0,1]))
    d=pd.read_pickle('/root/w/ex.pkl'); lean.NM.update(zip(Q,NQ))
    for nm,dd,kk,nn in (('FOUR LEANS',d.assign(kind=d.kind.map(G4)),Q,NQ),('EACH PLAY',d,['grounder','1to3','2toH','1toH','tag2','steal'],['grounder','first to third','second to home','first to home','tag from second','steal'])):
        t=R(dd[dd.pv.notna()],'p',kinds=kk); B=boot(t.who.max()+1); sp=o.speed.reindex(pd.MultiIndex.from_arrays([t.w,t.y])).values
        for ot in (False,True):
            C,c0,Cb,cb=link(*t.parts(other=ot),B); V=np.diag(C); Vb=np.einsum('bii->bi',Cb); r,rb=vec(t,sp,B,V,Vb)
            print('\n#### '+nm+(', one season with another' if ot else ', same season'))
            for lab,R_ in (('sprint speed taken as it stands',1.),('its noise out too, %.2f true'%rel,rel),('... %.2f true (one season apart, so real change counted as noise)'%r1,r1)):
                P=lambda c,s:(c-s[...,:,None]*s[...,None,:])/np.sqrt(np.clip(1-s[...,:,None]**2,.02,1)*np.clip(1-s[...,None,:]**2,.02,1)); s,sb=r/R_**.5,rb/R_**.5; M=P(c0,s); E=err(P(cb,sb)); yy='';
                if len(kk)==4 and not ot:
                    Z=[]
                    for y in Y3: mk=t.y==y; cy=link(*t.parts(mask=mk))[1]; ry,_=vec(t,np.where(mk,sp,np.nan),B[:2],np.diag(link(*t.parts(mask=mk))[0]),Vb[:2]); Z.append(P(cy,ry/R_**.5))
                    Z=np.array(Z); E=np.fmax(E,Z.std(0,ddof=1)/3**.5); yy='    years: '+'; '.join('%s with %s %s'%(nn[i],nn[j],' '.join('%+.2f'%q[i,j] for q in Z)) for i in range(4) for j in range(i))
                np.fill_diagonal(M,1); print(' '+lab+' | left to the runner, of 100 of each lean\'s difference: '+' '.join('%s %.0f (%.0f)'%(n,100*(1-x*x),100*np.std(1-np.clip(y,-1.2,1.2)**2)) for n,x,y in zip(nn,s,sb.T))); show(M,E,nn); yy and print(yy)
                if len(kk)==4: L,g,x2,_=fit(np.clip(M,-1.2,1.2),np.maximum(E,.03)); Lb=np.array([fit(np.clip(np.nan_to_num(k),-1.2,1.2),np.maximum(E,.03))[0] for k in P(cb,sb)[:300]]); print('    one factor: '+', '.join('%s %.2f (%.2f)'%(n,a,b) for n,a,b in zip(nn,L,Lb.std(0)))+' | misfit %.1f on 2 free'%x2)
    t=R(d.assign(kind=d.kind.map(G)),'pv',kinds=G5); B=boot(t.who.max()+1); f=withx(t,o,B,True,'burst'); print('\nBURST with each lean, speed out of both: '+', '.join('%s %+.2f (%.2f)'%(n,q[0],q[1]) for n,q in zip(N5,f)))
