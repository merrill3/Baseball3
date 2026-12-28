# 7b2f6h (594), 7: the control tested. Worlds: Ec (P0's plays, a ball through charged by Savant's shares), Gn (charged to the nearest), Vc (today's legs' own plays). Each played again by P0 and by today's legs: a world played by its own legs must read the ruler's own error; by the other's, that plus the true difference. Ns: MLB's rows with the written line's error dealt out anew within man and had/by.   python3 -W ignore same3.py MAKE|READ [YEARS=2026]
import sys; mk=sys.argv[1]=='MAKE'; Y=[a for a in sys.argv[2:] if '=' in a]; sys.argv=['x','P0-F']+(['YEARS=2024,2025,2026'] if mk else Y)
from sec import *
if mk:
    q=pd.read_pickle('/root/w/q.pkl'); X=np.fromfile('/root/w/q.f32','f4').reshape(-1,7); S=np.fromfile('/root/w/st-F.f32','f4').reshape(-1,16); at=pd.Series(np.arange(len(q)),q.ab).groupby(level=0).first()
    for z,a,near in (('Gn','P0-F',True),('Vc','v0-F',False)):
        m=ourj(oursown(a,near=near)); m=m[(m.ev>=85)&m.pos.isin([4,5,6])&m.ab.isin(at.index)].sample(frac=1,random_state=3).drop_duplicates('ab').reset_index(drop=True); m['st']=1-m.thru.astype(int); i=at[m.ab].values
        x=X[i].copy(); s=S[i].copy(); x[:,2]=m.ds+np.degrees(np.arcsin(np.clip(m.own/m.deep,-.6,.6))); x[:,6]=m.deep.clip(60,170); k=m.pos.values-3; j=np.arange(len(m)); s[j,4*k],s[j,4*k+1],s[j,4*k+2],s[j,4*k+3]=m.ds,m.deep,0,0; x.astype('f4').tofile('/root/w/%s.f32'%z); s.astype('f4').tofile('/root/w/st%s.f32'%z); m.to_pickle('/root/w/w%s.pkl'%z)
    pd.read_pickle('/root/w/same2.pkl').to_pickle('/root/w/wEc.pkl')
    e=pd.read_pickle('/root/w/same.pkl'); Xe=np.fromfile('/root/w/E.f32','f4').reshape(-1,7); Xn=np.fromfile('/root/w/N.f32','f4').reshape(-1,7); er=e.deep.values*(np.sin(np.radians(Xn[:,2]-e.ds.values))-np.sin(np.radians(Xe[:,2]-e.ds.values))); r=np.random.default_rng(4); no=np.zeros(len(e))
    for p in (4,5,6):
        for t in (0,1): k=((e.pos==p)&(e.st==t)).values; no[k]=r.permutation(er[k])
    x=Xe.copy(); x[:,2]=e.ds+np.degrees(np.arcsin(np.clip((e.own+no)/e.deep,-.6,.6))); x.astype('f4').tofile('/root/w/Ns.f32'); np.fromfile('/root/w/stE.f32','f4').tofile('/root/w/stNs.f32'); sys.exit()
C='i code who t x y tb r sx sy ft s ix iy m foul dive air bases draw x3 y3 x4 y4 x5 y5 x6 y6'.split(); qy=pd.read_pickle('/root/w/q.pkl').drop_duplicates('ab').set_index('ab').y; print(YR,'through of 100 less what those plays were: third short second (error of a middle about .3)')
def rd(w,a,mlb=False):
    m=pd.read_pickle('/root/w/same.pkl' if mlb else '/root/w/w%s.pkl'%w); yr=(m.y if mlb else m.ab.map(qy)).isin(YR).values; t=pd.DataFrame(np.fromfile('/root/w/t/%s-%s.f32'%(a,w),'f4').reshape(-1,28),columns=C); t['i']=t.i.astype(int); t=t[t.foul!=1]; ww=m.w.values if mlb else np.ones(len(m)); o=[]
    for p in (5,6,4): g=yr&(m.pos==p).values; k=g[t.i]; ot=(t.who.isin([6,7,8])|(t.who<0)).values[k]; o.append('%+.1f'%(100*np.average(ot,weights=ww[t.i][k])-100*np.average(1-m.st[g],weights=ww[g])))
    return ' '.join(o)
for n,w,a,b in (("MLB's rows, P0",'E','P0',True),("MLB's rows, today's",'E','v0',True),("MLB's rows, written error, P0",'N','P0',True),("MLB's rows, written error dealt anew, P0",'Ns','P0',True),("P0's world, P0",'Ec','P0',False),("P0's world, today's",'Ec','v0',False),("P0's world, nearest charged, P0",'Gn','P0',False),("today's world, today's",'Vc','v0',False),("today's world, P0",'Vc','P0',False)): print('  %-42s %s'%(n,rd(w,a,b)))
