# 7b2f6i (598): why the remade ruler wasn't 0 yet: the same worlds with his start and feet exactly known (no 15 ft cells, no whole feet): Xd Xn.   python3 -W ignore mandiag.py MAKE|READ
import sys; MKX=sys.argv[1]=='MAKE'; sys.argv=['man.py','READ']; exec(open('man.py').read().split("if __name__")[0].replace("mk=sys.argv[1]=='MAKE'","mk=False"))
if MKX:
    X=np.fromfile('/root/w/q.f32','f4').reshape(-1,7); S=np.fromfile('/root/w/st-F.f32','f4').reshape(-1,16); q=pd.read_pickle('/root/w/q.pkl'); at=pd.Series(np.arange(len(q)),q.ab).groupby(level=0).first()
    for z in 'dn':
        m=pd.read_pickle('/root/w/wP%s.pkl'%z); m['ds']=np.degrees(np.arctan2(m.sx_,m.sy_)); m['deep']=np.hypot(m.sx_,m.sy_); m['own']=m.true; i=at[m.ab].values; x=X[i].copy(); s=S[i].copy(); x[:,2]=m.ds+np.degrees(np.arcsin(np.clip(m.own/m.deep,-.6,.6))); x[:,6]=m.deep.clip(60,170); k=m.pos.values-3; j=np.arange(len(m)); s[j,4*k],s[j,4*k+1],s[j,4*k+2],s[j,4*k+3]=m.ds,m.deep,0,0
        x.astype('f4').tofile('/root/w/X%s.f32'%z); s.astype('f4').tofile('/root/w/stX%s.f32'%z); m.to_pickle('/root/w/wX%s.pkl'%z)
else:
    for z in ('Pd','Xd','Pn','Xn'):
        m=rows(z); print(z,'zero',sh(read(z,'P0',z[1],(2024,2025,2026),m=m)))
        t=pd.DataFrame(np.fromfile('/root/w/t/P0-%s.f32'%z,'f4').reshape(-1,28),columns=C28); t=t[t.foul==0]; i=t.i.astype(int).values; th=(t.who.isin([6,7,8])|(t.who<0)).values; him=(t.who.values+1==m.pos.values[i])&~th; A=np.abs(m.own.values[i]); st=m.st.values[i]
        print('   by feet aside 0 5 10 15 20 25-30 35+: rows were through', f5([100*(1-m.st[(m.own.abs()>=a)&(m.own.abs()<a+5)]).mean() for a in range(0,40,5)]),'| replays him',f5([100*him[(A>=a)&(A<a+5)].mean() for a in range(0,40,5)]),'through',f5([100*th[(A>=a)&(A<a+5)].mean() for a in range(0,40,5)]),'rows',f5([((m.own.abs()>=a)&(m.own.abs()<a+5)).sum()/100 for a in range(0,40,5)]),'mean c of those through', f5([100*m.c[(m.st==0)&(m.own.abs()>=a)&(m.own.abs()<a+5)].mean() for a in range(0,40,5)]),'nearest',f5([100*((t.r.values+1==m.pos.values[i])&th)[(A>=a)&(A<a+5)].sum()/th[(A>=a)&(A<a+5)].sum() for a in range(0,40,5)]))
