import numpy as np,pandas as pd
a=pd.read_pickle('slim.pkl'); a=a[~a.bunt&~a.col&(a.hc|a.foul)].copy(); a['unit']=a.who*2+a.R
def reg(q,X,y,g,cl=None):
    Z=pd.DataFrame(np.column_stack([X,y])); Z=(Z-Z.groupby(np.asarray(g)).transform('mean')).values
    X,y=Z[:,:-1],Z[:,-1]; A=np.linalg.pinv(X.T@X); b=A@X.T@y; e=y-X@b; S=pd.DataFrame(X*e[:,None]).groupby(q.who.values).sum().values; return b,np.sqrt(np.diag(A@S.T@S@A))
# H3b full depth profile, all launches, speeds held, relative to bin 27-30
t=a[a[['ad','aa','bs','ins','la','ev','dep','mph','ix']].notna().all(axis=1)].copy(); t['h']=100.*(t.ev>=95); cu=np.percentile(t[~t.foul].ins,[100/3,200/3]); t['side']=np.digitize(t.ins,cu); ed=np.arange(12,49,3)
print('H3b hard share by 3-in depth bin (starts 12..45) less bin 27-30, all launches, bat and pitch speed cells held')
for lab,d in (('FAIR',t[~t.foul]),('FAIR+FOUL',t)):
    for s,n in ((0,'out'),(2,'in')):
        q=d[(d.side==s)&(d.dep>=12)&(d.dep<48)]; k=np.digitize(q.dep,ed)-1; X=np.column_stack([(k==j) for j in range(12) if j!=5]).astype(float); b,se=reg(q,X,q.h.values,pd.factorize(pd.MultiIndex.from_arrays([np.round(q.bs/3),np.round(q.mph/4)]))[0])
        print('  %-9s %-3s'%(lab,n),' '.join('%+.0f'%v for v in np.insert(b,5,0)),'| max err %.1f'%se.max())
# ARC
CUT=[17.8,24.0,28.4,32.9,39.6]; w=a[a[['bs','dep','aa','mph','px','z']].notna().all(axis=1)&(a.bs>=50)].copy(); w['b']=np.digitize(w.dep,CUT)+1
def slope(q): b,s=reg(q,q.dep.values[:,None],q.bs.values,q.unit.values); return '%+.3f (%.3f) n %d'%(b[0],s[0],len(q))
mid=(w.px.abs()<.4)&(w.z>=2)&(w.z<=3); B=(w.b>=2)&(w.b<=5); A_=(w.pt=='FF')&(w.mph>=92)&mid&(w.st<2)&B
fairok=~w.foul&w.ev.notna()&w.la.notna()
print('A1 (a) FF 92+, middle, <2 strikes, bands 2-5, within batter-side: FAIR',slope(w[A_&fairok]),'| FOUL only',slope(w[A_&w.foul]),'| FAIR+FOUL',slope(w[A_]))
print('A2 (d) all pitches bands 2-5: FAIR',slope(w[B&fairok]),'| FAIR+FOUL',slope(w[B]))
q=w[A_]; print('   (a) foul share of touched by band 2..5:',' '.join('%.0f'%(100*q[q.b==j].foul.mean()) for j in (2,3,4,5)),'| mean bat speed FAIR by band',' '.join('%.1f'%q[(q.b==j)&~q.foul].bs.mean() for j in (2,3,4,5)),'| FOUL',' '.join('%.1f'%q[(q.b==j)&q.foul].bs.mean() for j in (2,3,4,5)))
for lab,qq in (('FAIR',w[A_&fairok]),('FAIR+FOUL',w[A_])):
    X=np.column_stack([(qq.b==j) for j in (2,3,5)]).astype(float); b,s=reg(qq,X,qq.bs.values,qq.unit.values); print('   (a) %s band steps vs band 4: b2 %+.2f b3 %+.2f b5 %+.2f (%.2f)'%(lab,*b,s[2]))
# CAP
f=w[fairok].copy(); g=f.groupby('unit').bs; f['n']=g.transform('size'); f['dv']=f.bs-g.transform('mean'); f=f[(f.n>=50)&(f.dv.abs()<=10)]; pc=np.where(f.pt.isin(['FF','SI','FC']),0,np.where(f.pt.isin(['CH','FS','FO','SC']),2,1)); f['ins2']=f.ins**2; f['z2']=f.z**2
def hold(m): p=pc[m.index.get_indexer(m.index)] if False else None
B2=f[(f.la>=10)&(f.la<=25)]; pcB=np.where(B2.pt.isin(['FF','SI','FC']),0,np.where(B2.pt.isin(['CH','FS','FO','SC']),2,1))
H=[(B2.b==j).values*1. for j in (1,2,3,5,6)]+[B2.ins.values,B2.z.values,B2.ins2.values,B2.z2.values,(pcB==1)*1.,(pcB==2)*1.]
def pieces(m,kn,extra): dv=m.dv.values; ks=[-99]+list(kn)+[99]; return [np.clip(dv,ks[i],ks[i+1]) for i in range(len(ks)-1)]+[m.mph.values]+extra
b,s=reg(B2,np.column_stack(pieces(B2,[2],[])),B2.ev.values,B2.unit.values); print('C1 B2 spline at +2, raw: below %+.3f (%.3f) past %+.3f (%.3f) n %d'%(b[0],s[0],b[1],s[1],len(B2)))
b,s=reg(B2,np.column_stack(pieces(B2,[2],H)),B2.ev.values,B2.unit.values); print('   held: below %+.3f (%.3f) past %+.3f (%.3f)'%(b[0],s[0],b[1],s[1]))
# finer depth hold: 2-inch depth bins instead of 6 bands
k=np.clip(np.round(B2.dep.values/2),4,24); D=[(k==j)*1. for j in np.unique(k)[1:]]; b,s=reg(B2,np.column_stack(pieces(B2,[2],D+H[5:])),B2.ev.values,B2.unit.values); print('   held with 2-in depth bins: below %+.3f (%.3f) past %+.3f (%.3f)'%(b[0],s[0],b[1],s[1]))
print('C2 knot scan (held, one knot): knot, below, past, SSR less best'); r=[]
for kn in (0,1,2,3,4,5,6):
    X=np.column_stack(pieces(B2,[kn],H)); Z=pd.DataFrame(np.column_stack([X,B2.ev.values])); Z=(Z-Z.groupby(B2.unit.values).transform('mean')).values; bb=np.linalg.lstsq(Z[:,:-1],Z[:,-1],rcond=None)[0]; r.append((kn,bb[0],bb[1],((Z[:,-1]-Z[:,:-1]@bb)**2).sum()))
m0=min(x[3] for x in r); print('  ',' ; '.join('%d: %+.2f %+.2f %.0f'%(x[0],x[1],x[2],x[3]-m0) for x in r))
for yv in (2024,2025,2026,'R','L'):
    m=B2[(B2.y==yv)] if isinstance(yv,int) else B2[B2.R==(yv=='R')]; ix=B2.index.get_indexer(m.index); b,s=reg(m,np.column_stack(pieces(m,[2,4],[h[ix] for h in H])),m.ev.values,m.unit.values); print('   3 pieces held %s: %+.2f (%.2f) | %+.2f (%.2f) | %+.2f (%.2f)'%(yv,b[0],s[0],b[1],s[1],b[2],s[2]))
# C3 Tweedie shrink for three pieces
x=B2.dv.values; gr=np.arange(-12,12.01,.25); h,_=np.histogram(x,bins=np.append(gr-.125,gr[-1]+.125)); kx=np.arange(-3,3.01,.25); kk=np.exp(-.5*(kx/.6)**2); fd=np.convolve(h,kk/kk.sum(),'same')+1e-9; dl=np.gradient(np.log(fd),gr)
for sg in (1.,1.5,2.,2.4):
    T=x+sg*sg*np.interp(x,gr,dl); X=np.column_stack([np.ones(len(x))]+[np.clip(x,lo,hi) for lo,hi in ((-99,2),(2,4),(4,99))]); bb=np.linalg.lstsq(X,T,rcond=None)[0]; print('C3 shrink at noise %.1f: below %.2f, +2 to +4 %.2f, past +4 %.2f'%(sg,*bb[1:]))
# C4 what makes dv: R2 of dv on depth (cubic), place, class, count within unit
Z=np.column_stack([B2.dep,B2.dep**2,B2.dep**3]); 
def r2(X): Zd=pd.DataFrame(np.column_stack([X,B2.dv.values])); Zd=(Zd-Zd.groupby(B2.unit.values).transform('mean')).values; bb=np.linalg.lstsq(Zd[:,:-1],Zd[:,-1],rcond=None)[0]; return 1-((Zd[:,-1]-Zd[:,:-1]@bb)**2).sum()/(Zd[:,-1]**2).sum()
cnt=[(B2.st==2)*1.,(B2.st==0)*1.,((B2.balls-B2.st)>=2)*1.]
print('C4 share of within-batter dv variance (la 10-25): depth cubic %.2f; +place,class %.2f; +count %.2f; count alone %.3f | dv SD %.2f; share of dv>2 balls in bands 5-6: %.0f vs %.0f for dv<2'%(r2(Z),r2(np.column_stack([Z]+H[5:])),r2(np.column_stack([Z]+H[5:]+cnt)),r2(np.column_stack(cnt)),B2.dv.std(),100*(B2.b[B2.dv>2]>=5).mean(),100*(B2.b[B2.dv<=2]>=5).mean()))
