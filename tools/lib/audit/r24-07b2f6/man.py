# 7b2f6i (598), 1: "the plays run again" remade: his ball against his ball (plan.md). Worlds: ours by P0 or today's legs, charged by Savant's shares (d) or to the nearest (n); and MLB's rows.   python3 -W ignore man.py MAKE | READ [YEARS=2026]
import sys; mk=sys.argv[1]=='MAKE'; Y=[a for a in sys.argv[2:] if '=' in a]; X_=[a for a in sys.argv[2:] if '=' not in a]; sys.argv=['x','P0-F']+(['YEARS=2024,2025,2026'] if mk else Y)
from sec import *
WD={'Pd':('P0-F',False),'Pn':('P0-F',True),'Td':('v0-F',False),'Tn':('v0-F',True)}; C28='i code who t x y tb r sx sy ft s ix iy m foul dive air bases draw x3 y3 x4 y4 x5 y5 x6 y6'.split()
if mk:
    q=pd.read_pickle('/root/w/q.pkl'); X=np.fromfile('/root/w/q.f32','f4').reshape(-1,7); S=np.fromfile('/root/w/st-F.f32','f4').reshape(-1,16); at=pd.Series(np.arange(len(q)),q.ab).groupby(level=0).first(); yy=q.drop_duplicates('ab').set_index('ab').y
    for z,(a,near) in WD.items():
        m=ourj(oursown(a,near=near)); m=m[(m.ev>=85)&m.pos.isin([4,5,6])&m.ab.isin(at.index)].sample(frac=1,random_state=3).drop_duplicates('ab').reset_index(drop=True); m['st']=1-m.thru.astype(int); m['y']=m.ab.map(yy); m['R']=m.R.astype(bool); i=at[m.ab].values
        x=X[i].copy(); s=S[i].copy(); x[:,2]=m.ds+np.degrees(np.arcsin(np.clip(m.own/m.deep,-.6,.6))); x[:,6]=m.deep.clip(60,170); k=m.pos.values-3; j=np.arange(len(m)); s[j,4*k],s[j,4*k+1],s[j,4*k+2],s[j,4*k+3]=m.ds,m.deep,0,0; x.astype('f4').tofile('/root/w/%s.f32'%z); s.astype('f4').tofile('/root/w/st%s.f32'%z); m.to_pickle('/root/w/w%s.pkl'%z)
        d=(m.own-m.true)[m.st==1]; e=(m.own-m.true)[m.st==0]; print(z,len(m),'own as Savant writes it less the truth, feet, sd: had %.1f through %.1f'%(d.std(),e.std()))
    sys.exit()
CH=np.diff(np.c_[np.zeros(128),charge()],axis=1); EV=[85,90,95,100,105,140]; OW=np.arange(-60,61,2.5)
def rows(w):
    m=pd.read_pickle('/root/w/same.pkl' if w=='E' else '/root/w/w%s.pkl'%w); m['g']=m.ds+np.degrees(np.arcsin(np.clip(m.own/m.deep,-.6,.6))); m['w']=m.w if w[0] in 'EK' else 1.; m['c']=CH[ck(m.R,m.g,m.ev),m.pos.values.astype(int)-3]; m['cell']=((m.pos.astype(int)*10+m.R.astype(int))*10+np.digitize(m.ev,[92,99]))*10**4+np.digitize(m.own,OW)*50+np.clip(((m.g+50)//4).astype(int),0,24); m['big']=m.pos.astype(int)*10**5+(np.digitize(m.ev,EV)-1)*1000+np.digitize(m.own,OW); return m
_M={}
def ends(w,a,m):   # each row's own replays: through (T), through and he the nearest (N), had by him (H)
    if (w,a) not in _M:
        t=np.fromfile('/root/w/t/%s-%s.f32'%(a,w),'f4').reshape(-1,28)[:,[0,2,7,15]]; t=t[t[:,3]==0]; i=t[:,0].astype(int); who=t[:,1]; th=(who<0)|((who>=6)&(who<=8)); p=m.pos.values[i]; n=len(m); _M[w,a]=(np.bincount(i,th,n),np.bincount(i,th&(t[:,2]+1==p),n),np.bincount(i,(who+1==p)&~th,n))
    return _M[w,a]
def read(w,a,ch,yr,keep=None,m=None,each=False):   # ours through of 100 on his rows less what they were: every row its own answer from its own replays; none (a teammate always): the mean of like rows
    m=rows(w) if m is None else m; k=m.y.isin(yr).values&(True if keep is None else keep); T,N,H=ends(w,a,m); c=m.c.values if ch=='d' else 1.; t=c*T if ch=='d' else N; e=pd.Series(np.where(t+H>0,t/np.maximum(t+H,1e-9),np.nan)); e=e.fillna(e.groupby(m.big.values).transform('mean')).fillna(e.mean()).values
    if each: return e
    o=[]
    for p in (5,6,4): g=k&(m.pos==p).values; ww=m.w.values[g]; d=e[g]-(1-m.st.values[g]); o.append((100*np.average(d,weights=ww),100*np.sum((ww*(d-np.average(d,weights=ww)))**2)**.5/ww.sum(),100*np.average(1-m.st.values[g],weights=ww)))
    return o
sh=lambda o:' | '.join('%+.1f (%.1f)'%(x[0],x[1]) for x in o)
def loss(m,seed=7,far=True):   # Savant's lost balls through, put on ours
    r=np.random.default_rng(seed); v=m.own.abs().values+r.normal(0,4,len(m)) if far else r.random(len(m)); keep=np.ones(len(m),bool)
    for p in (4,5,6):
        for l,h,s in ((88,95,.03),(95,102,.08),(102,140,.10)): k=((m.pos==p)&(m.st==0)&(m.ev>=l)&(m.ev<h)).values; keep&=~(k&(v>np.quantile(v[k],1-s)))
    return keep
if __name__=='__main__':
    YS=((2024,2025),(2026,))
    for yr in YS:
        print(yr,'third | short | second, of 100 (error)')
        for w,own_,oth in (('Pd','P0','v0'),('Pn','P0','v0'),('Td','v0','P0'),('Tn','v0','P0')):
            m=rows(w); ch=w[1]; z=read(w,own_,ch,yr,m=m); k=read(w,oth,ch,yr,m=m); m2=rows(oth.replace('v0','T').replace('P0','P')+ch); was=lambda q:[100*(1-q.st[(q.pos==p)&q.y.isin(yr)]).mean() for p in (5,6,4)]; a,b=was(m),was(m2)
            print('  %s zero: %s || the other legs less its own: %s; simply played %s || with Savant\'s loss, farthest first: %s; at random %s'%(w,sh(z),s4([x[0]-y[0] for x,y in zip(k,z)],'%+.1f'),s4([y-x for x,y in zip(a,b)],'%+.1f'),sh(read(w,own_,ch,yr,loss(m),m)),s4([x[0] for x in read(w,own_,ch,yr,loss(m,far=False),m)],'%+.1f')))
