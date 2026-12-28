# 7b2f6f (583), 4: MLB's own plays run again: every joined play 85 up at third, short, second, with the man on MLB's start and the ball past him by exactly MLB's feet (Savant's distance and side; W: the same men, but the ball along its written direction, as the bench throws it; N: Savant's line with the written direction's own error put back, my cells' blur taken out; H and O: every ball .5 and 1 ft farther aside; E1: .5 ft more on balls had, 1 ft more on balls got by, for Savant's point: 582), same speed, launch, bases, side. No charging, no starts, no directions left to argue about.   python3 -W ignore same.py MAKE | python3 -W ignore same.py READ ARMS.. [YEARS=2026]
import sys; V=[a for a in sys.argv[1:] if '=' not in a]; Y=[a for a in sys.argv[1:] if '=' in a]; HF=next((int(a[5:]) for a in Y if a[:5]=='HALF='),None); Y=[a for a in Y if a[:5]!='HALF=']; mk=V[0]=='MAKE'; sys.argv=['x','v0']+(['YEARS=2024,2025,2026'] if mk else Y)
from sec import *
if mk:
    m=mlbj(); m['ab']=m.game_pk*1000+m.at_bat_number; q=pd.read_pickle('/root/w/q.pkl'); X=np.fromfile('/root/w/q.f32','f4').reshape(-1,7); S=np.fromfile('/root/w/st-F.f32','f4').reshape(-1,16); at=pd.Series(np.arange(len(q)),q.ab).groupby(level=0).first(); m=m[m.ab.isin(at.index)].drop_duplicates('ab').reset_index(drop=True); i=at[m.ab].values
    e_=np.nan_to_num(m.deep*np.sin(np.radians(X[i][:,2]-m.ds))-m.own); u_=np.random.default_rng(8)
    for g in ((m.pos==p)&(m.st==t) for p in (5,6,4) for t in (0,1)):
        v=e_[g]; lo,hi=np.percentile(v,[1,99]); vv=np.clip(v,lo,hi).var(); f=max(0,1-(15**2/12+1/12)/vv)**.5; e_[g]=(np.clip(v,-60,60)-v.mean())*f; print(PN[m.pos[g].iloc[0]],'got by' if m.st[g].iloc[0]==0 else 'had','written line less Savant\'s, feet: sd %.1f, of it mine (cells) 4.3, left %.1f; 10 90 after %s'%(vv**.5,e_[g].std(),f5(np.percentile(e_[g],[10,90]))))
    for z in ('E','E1','W','N','H','O'):
        x=X[i].copy(); s=S[i].copy(); own=m.own+np.sign(m.own)*(np.where(m.st==1,.5,1.) if z=='E1' else 0); own=own+(e_ if z=='N' else 0)+np.sign(m.own)*dict(H=.5,O=1.).get(z,0); x[:,2]=m.ds+np.degrees(np.arcsin(np.clip(own/m.deep,-.6,.6))); x[:,2]=X[i][:,2] if z=='W' else x[:,2]; x[:,6]=X[i][:,6] if z=='W' else m.deep.clip(60,170); k=m.pos.values-3; j=np.arange(len(m)); s[j,4*k],s[j,4*k+1],s[j,4*k+2],s[j,4*k+3]=m.ds,m.deep,0,0
        x.astype('f4').tofile('/root/w/%s.f32'%z); s.astype('f4').tofile('/root/w/st%s.f32'%z)
    m.to_pickle('/root/w/same.pkl'); print('plays',len(m)); sys.exit()
m=pd.read_pickle('/root/w/same.pkl'); C='i code who t x y tb r sx sy ft s ix iy m foul dive air bases draw x3 y3 x4 y4 x5 y5 x6 y6'.split(); F5=(0,5,10,15,20,25,30); yr=m.y.isin(YR)&((m.game_pk%2==HF) if HF is not None else True); print(YR,'plays',yr.sum())
def T(a): o=pd.DataFrame(np.fromfile('/root/w/t/%s.f32'%a,'f4').reshape(-1,28),columns=C); o['i']=o.i.astype(int); d=m.iloc[o.i].reset_index(drop=True); d['oh']=o.who; d['c']=o.code; d['foul']=o.foul==1; d['ob']=o.bases; return d[yr.values[o.i]&~d.foul].copy()
R={}
for a in V[1:]:
    d=T(a); d['OT']=d.oh.isin([6,7,8])|(d.oh<0); d['OS']=1.-d.OT; d['same']=d.oh+1==d.pos; d['OH']=(d.ob>0)&(d.c!=7); d['A']=d.own.abs(); d['dive_']=0; R[a]=d
d=next(iter(R.values())); W=lambda x,c:100*np.average(x[c].astype(float),weights=x.w); d['MH']=(d.hit>0)&(d.st==1); d['MT']=1-d.st
kk=lambda x,c:f5([W(x[(x.A>=l)&(x.A<h)],c) for l,h in zip(F5,F5[1:])],'%4.0f')
print('of 100 of these plays, by feet aside 0 5 10 15 20 25-30, then all: past the infield | had but a hit')
for p in (5,6,4):
    x=d[d.pos==p]; print(' %s MLB     %s = %4.1f | %s = %4.1f'%(PN[p],kk(x,'MT'),W(x,'MT'),kk(x,'MH'),W(x,'MH')))
    for a,e in R.items(): x=e[e.pos==p].assign(HH=lambda z:z.OH&~z.OT); print('    %-7s %s = %4.1f | %s = %4.1f | had by another %4.1f'%(a,kk(x,'OT'),W(x,'OT'),kk(x,'HH'),W(x,'HH'),W(x.assign(o=~x.OT&~x.same),'o')))
print('feet farther (less: shorter) than MLB\'s on the very same balls, at equal seconds (error by fielders); all balls 5 to 30 aside past him (another\'s ball out)')
for a,e in R.items():
    r=[]
    for p,s,n in SD:
        o=e[e.same|e.OT].assign(st=lambda z:z.OS); u,ue=eq(cut(e,p,s,(85,130)),cut(o,p,s,(85,130)),s); r.append('%s %+.1f (%.1f)'%(n,u,ue()))
    print('  %-7s %s'%(a,' | '.join(r)))
