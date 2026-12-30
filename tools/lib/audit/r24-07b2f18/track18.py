# 7b2f18 (683): why18.py's split again with MLB's balls that an infielder or an outfielder had read where Savant tracked them (631a: the written place of an infielder's ball is pulled to where he stands): each such ball is dealt the tracked-less-written difference of a joined play (join.py's j.pkl) of the same man, side of the plate and written direction (2.5 degrees), hits from hits, outs from outs. The pitcher's and catcher's balls have no tracked place: as written.
#   python3 -I -W ignore track18.py ARM NSET
import os,sys; H=os.path.dirname(os.path.abspath(sys.argv[0])); os.chdir(H); AV=sys.argv[1:]; exec(open('lib18.py').read())
def make():
    p='/root/w/mlb18t.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    L=[]
    for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
        d=pd.read_csv(f,encoding='utf-8-sig',usecols=['launch_angle','launch_speed','hit_location','des','home_team','game_year','events','hc_x','hc_y','stand']); d=d[~d.des.fillna('').str.lower().str.contains('bunt')&(d.home_team!='COL')&(d.events!='home_run')&(d.launch_angle<10)&d.launch_speed.notna()&d.hc_x.notna()]
        hit=d.events.isin(['single','double','triple']); L.append(pd.DataFrame(dict(ev=d.launch_speed,la=d.launch_angle,man=d.hit_location.fillna(0).astype(int),y=d.game_year,R=d.stand=='R',hit=hit,wp=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y)))))
    m=pd.concat(L,ignore_index=True); m['chop']=m.la<-15; m['kind']=kind(m.ev,m.chop); j=pd.read_pickle('/root/w/j.pkl'); j=j[j.launch_angle<10]; j=j.assign(R=j.stand=='R',d=j.tp-j.wp,b=np.round(j.wp/2.5)); r=np.random.default_rng(1)
    m['b']=np.round(m.wp/2.5); m['p']=m.wp; m['got']=m.man.isin([1,2]); G={k:g.d.values for k,g in j[j.hit==0].groupby(['pos','R','b'])}; GH={k:g.d.values for k,g in j[j.hit==1].groupby(['R','b'])}; add=np.zeros(len(m)); got=m.got.values.copy()
    for hits in (0,1):
        s=m[(m.hit==bool(hits))&~m.man.isin([1,2])]
        for k,g in s.groupby(['R','b'] if hits else ['man','R','b']):
            v=(GH if hits else G).get(k)
            if v is not None and len(v)>=5: add[g.index]=r.choice(v,len(g)); got[g.index]=True
    m['p']=m.wp+add; m['got']=got; m.to_pickle(p); return m
M=make(); o,W,T,k=ours18(AV[0],int(AV[1])); NM,NO=len(M),len(o); M['pw']=(M.man==1)*1.; o['p']=np.degrees(np.arcsin(np.clip(o.side/55,-1,1))); print('MLB balls dealt a tracked place or his own: %.0f of 100'%(100*M.got.mean()))
print('1. balls within 10 degrees of the middle, of 100 of the kind: MLB as written, MLB tracked (years), ours')
f=lambda p:100*(np.abs(p)<10).mean()
for i,n in enumerate(KN+['all']): a,b=M[(M.kind==i)|(i==4)],o[(o.kind==i)|(i==4)]; print('  %-14s %.1f  %.1f (%s)  %.1f'%(n,f(a.wp),f(a.p),' '.join('%.1f'%f(a.p[a.y==y]) for y in (2024,2025,2026)),f(b.p)))
print('2. his balls of 1,000 low balls, and the gap split at the mean of the other (cells: 5 mph by degrees 0 5 10 15 20 30 45)')
E=[5,10,15,20,30]; c=lambda d:(np.digitize(np.abs(d.p),E)*30+np.clip(d.ev//5,0,29)).astype(int)
for i,n in enumerate(KN):
    a,b=M[M.kind==i],o[o.kind==i]; fa,fb=(np.bincount(c(d),minlength=180)*1000/N for d,N in ((a,NM),(b,NO))); ra,rb=(np.bincount(c(d),d.pw,180)*1000/N/np.maximum(f,1e-9) for d,N,f in ((a,NM,fa),(b,NO,fb)))
    z=lambda x:x[:60].sum(); print('  %-14s MLB %.1f ours %.1f | balls there %+.1f, how often %+.1f | within 10 degrees: balls %.1f %.1f (x%.2f), his of 100 %.0f %.0f; wider: his of 1,000 %.1f %.1f, of 100 %.1f %.1f'%(n,(fa*ra).sum(),(fb*rb).sum(),((fb-fa)*(ra+rb)/2).sum(),((rb-ra)*(fa+fb)/2).sum(),z(fa),z(fb),z(fb)/z(fa),100*z(fa*ra)/z(fa),100*z(fb*rb)/z(fb),(fa*ra)[60:].sum(),(fb*rb)[60:].sum(),100*(fa*ra)[60:].sum()/fa[60:].sum(),100*(fb*rb)[60:].sum()/fb[60:].sum()))
