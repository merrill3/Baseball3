# 7b2f6h (594), 6: the control for "the plays run again" (same.py): OUR OWN plays, whose starts know nothing of the ball, run again the same way. MAKE writes E' (Ec), N' (Nc: MLB's written-line error put on, drawn within man and had/by); READ compares with what those plays were.   python3 -W ignore same2.py MAKE|READ [YEARS=2026]
import sys; mk=sys.argv[1]=='MAKE'; Y=[a for a in sys.argv[2:] if '=' in a]; sys.argv=['x','P0-F']+(['YEARS=2024,2025,2026'] if mk else Y)
from sec import *
if mk:
    q=pd.read_pickle('/root/w/q.pkl'); X=np.fromfile('/root/w/q.f32','f4').reshape(-1,7); S=np.fromfile('/root/w/st-F.f32','f4').reshape(-1,16); at=pd.Series(np.arange(len(q)),q.ab).groupby(level=0).first()
    e=pd.read_pickle('/root/w/same.pkl'); Xe=np.fromfile('/root/w/E.f32','f4').reshape(-1,7); Xn=np.fromfile('/root/w/N.f32','f4').reshape(-1,7); er=e.deep.values*(np.sin(np.radians(Xn[:,2]-e.ds.values))-np.sin(np.radians(Xe[:,2]-e.ds.values)))
    m=ourj(oursown('P0-F')); m=m[(m.ev>=85)&m.pos.isin([4,5,6])&m.ab.isin(at.index)].sample(frac=1,random_state=3).drop_duplicates('ab').reset_index(drop=True); print(list(m.columns)); m['st']=1-m.thru.astype(int); i=at[m.ab].values; r=np.random.default_rng(9); no=np.zeros(len(m))
    for p in (4,5,6):
        for t in (0,1): k=((m.pos==p)&(m.st==t)).values; no[k]=r.choice(er[((e.pos==p)&(e.st==t)).values],k.sum())
    for z in ('Ec','Nc'):
        x=X[i].copy(); s=S[i].copy(); own=m.own.values+(no if z=='Nc' else 0); x[:,2]=m.ds+np.degrees(np.arcsin(np.clip(own/m.deep,-.6,.6))); x[:,6]=m.deep.clip(60,170); k=m.pos.values-3; j=np.arange(len(m)); s[j,4*k],s[j,4*k+1],s[j,4*k+2],s[j,4*k+3]=m.ds,m.deep,0,0; x.astype('f4').tofile('/root/w/%s.f32'%z); s.astype('f4').tofile('/root/w/st%s.f32'%z)
    m.to_pickle('/root/w/same2.pkl'); print('plays',len(m),'through',m.thru.mean()); print('error put on, sd',no.std()); sys.exit()
m=pd.read_pickle('/root/w/same2.pkl'); C='i code who t x y tb r sx sy ft s ix iy m foul dive air bases draw x3 y3 x4 y4 x5 y5 x6 y6'.split(); yr=m.y.isin(YR) if 'y' in m else m.ab.map(pd.read_pickle('/root/w/q.pkl').drop_duplicates('ab').set_index('ab').y).isin(YR); m['A']=m.own.abs()
v=m.A+np.random.default_rng(7).normal(0,4,len(m)); lost=np.zeros(len(m),bool)
for p in (4,5,6): k=(m.pos==p)&(m.st==0); lost|=k&(v>np.quantile(v[k],.92))
print(YR,'plays',yr.sum())
for nm,keep in (('all kept',~lost|True),('8 of 100 through lost, farthest first',~lost)):
    print(nm)
    for p in (5,6,4):
        o=[]
        for a in ('Ec','Nc'):
            t=pd.DataFrame(np.fromfile('/root/w/t/P0-%s.f32'%a,'f4').reshape(-1,28),columns=C); t['i']=t.i.astype(int); t=t[t.foul!=1]; g=(yr&keep&(m.pos==p)).values[t.i]; t=t[g]; ot=(t.who.isin([6,7,8])|(t.who<0)).values; A=m.A.values[t.i]; o.append((100*ot.mean(),f5([100*ot[(A>=l)&(A<l+5)].mean() for l in range(0,30,5)])))
        z=m[yr&keep&(m.pos==p)]; print('  %s was %.1f (%s) | E\' %.1f %+.1f (%s) | N\' %.1f, N\' less E\' %+.1f (%s)'%(PN[p],100*(1-z.st).mean(),f5([100*(1-z.st[(z.A>=l)&(z.A<l+5)]).mean() for l in range(0,30,5)]),o[0][0],o[0][0]-100*(1-z.st).mean(),o[0][1],o[1][0],o[1][0]-o[0][0],o[1][1]))
