# 7b2f52 (720): shared. MLB's low balls with their tracked places (plays he ran back on kept), ours off the season files, and the two re-weightings. Counts only.
import os,sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'../r24-07b2f24')); sys.path.insert(0,os.path.join(H,'../r24-07b2f'))
import lib24 as A, json
from lib24 import *
from multiprocessing import Pool
OUT=os.path.join(H,'out/'); MEN=[(3,'first'),(4,'second'),(5,'third'),(6,'short'),(1,'pitcher')]; B2=127.28; B1=(63.64,63.64)
STN=['nobody','first only, <2 out','rest']; SPD=[('all',0,200),('<75',0,75),('75-95',75,95),('95+',95,200)]
def state(d): return np.where(d.bases==0,0,np.where((d.bases==1)&(d.outs<2),1,2))
def nback():   # join.py's rule, every way he ran kept: one tracked play to one ball, by season, month, man, side, result, whole mph, home
    import join as J
    p=W+'j52.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    with Pool(4) as P: a=pd.concat(P.map(J.oaa,sorted(glob.glob(W+'oaa/*.json')),chunksize=1),ignore_index=True); b=pd.concat(P.map(J.sea,sorted(glob.glob(W+'bip/bip-*.csv'))),ignore_index=True).drop_duplicates(['game_pk','at_bat_number'])
    for c in a.columns.difference(['stand','way']): a[c]=pd.to_numeric(a[c],errors='coerce')
    b=b[~b.des.fillna('').str.contains(r'\bbunt')&b.launch_speed.notna()].copy(); b['y']=b.game_date.str[:4].astype(int); b['mo']=b.game_date.str[5:7].astype(int); b['hit']=b.events.isin(['single','double','triple'])*1; b['err']=b.events.eq('field_error')*1; b['mph']=np.floor(b.launch_speed+.5); b['home']=(b.inning_topbot=='Top')*1; L=[]
    for p_ in (3,4,5,6): q=b.copy(); q['id']=q['fielder_%d'%p_]; q['pos']=p_; L.append(q[(q.hit==1)|(q.hit_location==p_)])
    b=pd.concat(L); key='y mo id pos stand hit err mph home'.split(); u=lambda d:d[~d.duplicated(key,keep=False)]; j=u(a).merge(u(b),on=key,suffixes=('','_s')); j=j[j.launch_angle<10]
    j=j[['game_pk','at_bat_number','pos','sx','sy','ix','iy','way','ft']].drop_duplicates(['game_pk','at_bat_number']); j.to_pickle(p); return j
def M():
    p=W+'m52.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    L=[]; C='launch_angle launch_speed hit_location des home_team game_year events stand on_1b on_2b on_3b outs_when_up hc_x hc_y game_pk at_bat_number fielder_3 fielder_4 fielder_5 fielder_6'.split()
    for f in sorted(glob.glob(W+'bip/bip-*.csv')):
        d=pd.read_csv(f,encoding='utf-8-sig',usecols=C); s=d.des.fillna(''); d=d[d.launch_angle.notna()&d.launch_speed.notna()&(d.launch_angle<10)&~s.str.lower().str.contains('bunt')&(d.home_team!='COL')]; s=d.des.fillna('')
        of=s.str.contains('deflected by')&s.str.extract(r'^(.*?)(?:, deflected by|\. )',expand=False).fillna('').str.contains(r'\bto (?:left|center|right) fielder'); hit=d.events.isin(['single','double','triple'])
        c=~hit&(d.events!='field_error')&s.str.lower().str.contains(r'\b(?:lines|flies|pops|lined|line drive|fly ball|sharp line)\b')
        L.append(pd.DataFrame(dict(gp=d.game_pk,ab=d.at_bat_number,ev=d.launch_speed,la=d.launch_angle,man=d.hit_location.fillna(0).astype(int),of=of,y=d.game_year,hit=hit,err=d.events=='field_error',caught=c,L=(d.stand=='L')*1,bases=d.on_1b.notna()*1+d.on_2b.notna()*2+d.on_3b.notna()*4,outs=d.outs_when_up,x=(d.hc_x-126)*2.375,z=(205-d.hc_y)*2.375)))
    m=pd.concat(L,ignore_index=True).drop_duplicates(['gp','ab'],keep='last'); j=nback().rename(columns={'game_pk':'gp','at_bat_number':'ab'}); j['tx'],j['ty'],j['sx'],j['sy']=j.ix+7,j.iy-6.5,j.sx+7,j.sy-6.5
    m=m.merge(j[['gp','ab','pos','tx','ty','sx','sy','way']],on=['gp','ab'],how='left').drop(columns=['gp','ab']).reset_index(drop=True); m=placed52(m); m.to_pickle(p); return m
def placed52(m):   # lib24's placed() wants its own starts frame; same columns
    return A.placed(m)
def O(arm):
    o=ours(arm); r=np.random.default_rng(5); Gx=lambda v:np.round(v/15)*15; Gz=lambda v:np.round((v-.5)/15)*15+.5;   # MLB's own squares (grid.py): lib24's sit half a square off
    o['rx'],o['rz']=o.x,o.z; o['qx'],o['qz']=Gx(o.x),Gz(o.z)
    f=o.man.between(3,6); o['g']=np.where(f,dg(o.qx+r.uniform(-7.5,7.5,len(o)),o.qz+r.uniform(-7.5,7.5,len(o))),o.g)
    i=o.man.clip(3,6).values; S=np.stack([o[['x%d'%p,'y%d'%p]].values for p in (3,4,5,6)],1)[np.arange(len(o)),i-3]; o['ax'],o['az']=S[:,0],S[:,1]; o['sx'],o['sy']=Gx(S[:,0]),Gz(S[:,1]); return o
def prep(d,mlb):   # st, had, the place on its square spread over it (hx, hz), the weight w0 (MLB: tracked weighted up to all had)
    d=d[~d.caught.astype(bool)]; z=d.g.isna()
    if z.any(): print('no place on any list, left out: %d of %d'%(z.sum(),len(d))); d=d[~z]
    d=d.copy(); d['st']=state(d); r=np.random.default_rng(7); u=lambda:r.uniform(-7.5,7.5,len(d)); d['w']=1.
    if mlb:
        d['man']=np.where(d.of&(d.man<7),0,d.man); t=(d.man.between(3,6)&(d.pos==d.man)&d.tx.notna()).values; d['trk']=t; d['hx']=np.where(t,d.tx,d.x)+np.where(t,u(),0); d['hz']=np.where(t,d.ty,d.z)+np.where(t,u(),0)
        q=d.man.between(3,6).values; k=[d.man,d.L,d.st,np.digitize(d.ev,[75,95]),d.hit,d.y]; n=d.groupby(k).trk.transform('size'); s=d.groupby(k).trk.transform('sum'); d['w']=np.where(q,np.where(t,n/s.clip(lower=1),0.),1.)
    else: d['trk']=True; f=(d.man<3).values; d['hx']=np.where(f,d.rx,d.qx+u()); d['hz']=np.where(f,d.rz,d.qz+u())
    d['had']=d.man.isin([1,3,4,5,6]); d['r']=np.hypot(d.hx,d.hz); d['b']=dg(d.hx,d.hz); d['d2']=np.hypot(d.hx,d.hz-B2); d['d1']=np.hypot(d.hx-B1[0],d.hz-B1[1]); return d
CE=['L','st']
def key1(d): return d.L*1_000_000+d.st*100_000+np.digitize(d.ev,[75,95])*10_000+np.digitize(d.la,[-15,0])*1000+(np.clip(np.floor((d.g+60)/5),0,23)).astype(int)
def rew1(m,o):   # the bat: every low ball, side by state; MLB's share of each cell. Returns weights and the share of MLB's balls in cells we have none of
    km,ko=key1(m).values,key1(o).values; a=pd.Series(km).value_counts(); b=pd.Series(ko).value_counts(); f=(a/len(m))/(b/len(o)); return f.reindex(ko).fillna(0).values,a[~a.index.isin(b.index)].sum()/len(m)
def key2(d): return d.man*10_000_000+d.L*1_000_000+d.st*100_000+(np.digitize(np.hypot(d.sx,d.sy),np.arange(75,181,15)))*100+(np.clip(np.floor((dg(d.sx,d.sy)+60)/5),0,23)).astype(int)
def rew2(m,o,w):   # the start, among balls a man had, within man, side, state
    i,j=(m.man.between(3,6)&m.trk).values,o.man.between(3,6).values; km,ko=key2(m[i]),key2(o[j]); a=m.w[i].groupby(km.values).sum(); b=pd.Series(w[j]).groupby(ko.values).sum(); g=lambda s:s/s.groupby(s.index//100000).transform('sum'); a2,b2=g(a),g(b); f=(a2/b2).reindex(ko.values).fillna(0).values; x=w.copy(); v=w[j]*f
    c=(ko//100000).values; n=pd.Series(w[j]).groupby(c).sum()/pd.Series(v).groupby(c).sum(); x[j]=v*n.reindex(c).values; return x,a2[~a2.index.isin(b2.index)].sum()/a2.sum()
def share(d,w,q,base):   # of 100 base balls, those in q: value, error (the larger of count and years), years
    w=np.asarray(w); B=base; n=w[B].sum(); p=w[B&q].sum()/n; ne=n*n/(w[B]**2).sum(); v=[w[B&q&(d.y.values==y)].sum()/w[B&(d.y.values==y)].sum() for y in sorted(d.y.unique())]; return 100*p,100*max(np.sqrt(p*(1-p)/ne),np.std(v,ddof=1)/np.sqrt(len(v))),[100*x for x in v]
def wq(x,w,q):
    i=np.argsort(x); c=np.cumsum(w[i]); return [np.interp(k/100*c[-1],c-w[i]/2,x[i]) for k in q] if len(x)>20 else [np.nan]*len(q)
def fr(s): return '%.1f (%s) %.1f'%(s[0],' '.join('%.1f'%x for x in s[2]),s[1])
def star(a,b): return '*' if abs(a[0]-b[0])>2*np.hypot(a[1],b[1]) else ''
