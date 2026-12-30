# 7b2f24 (693): shared. MLB's low balls (launch under 10) with who the search file names, whether an outfielder ended with a ball off a glove (651a's reading of the words; only the flag is kept), a place (tracked, borrowed or written); ours from rec666.js's rows. Counts only.
import os,sys,csv,glob,numpy as np,pandas as pd
Y=(2024,2025,2026); SE=(631,632,633,634); N4=((3,'first'),(4,'second'),(5,'third'),(6,'short')); W='/root/w/'
dg=lambda x,y:np.degrees(np.arctan2(x,y)); held=lambda b:((b==1)|(b==5)).astype(int)
def mlb():
    p=W+'mlb24.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    Q={(y,int(r['player_id'])):float(r['hp_to_1b']) for y in Y for r in csv.DictReader(open(W+'sprint-%d.csv'%y,encoding='utf-8-sig')) if r['hp_to_1b']}
    J=pd.read_pickle(W+'j.pkl'); J=J.drop_duplicates(['game_pk','at_bat_number']).set_index(['game_pk','at_bat_number'])[['tx','ty','sx','sy','ft','pos']]; L=[]
    for f in sorted(glob.glob(W+'bip/bip-*.csv')):
        d=pd.read_csv(f,encoding='utf-8-sig',usecols='launch_angle launch_speed hit_location des home_team game_year batter events stand on_1b on_2b on_3b outs_when_up hc_x hc_y game_pk at_bat_number'.split()); s=d.des.fillna(''); d=d[d.launch_angle.notna()&d.launch_speed.notna()&(d.launch_angle<10)&~s.str.lower().str.contains('bunt')&(d.home_team!='COL')]; s=d.des.fillna('')
        of=s.str.contains('deflected by')&s.str.extract(r'^(.*?)(?:, deflected by|\. )',expand=False).fillna('').str.contains(r'\bto (?:left|center|right) fielder')
        L.append(pd.DataFrame(dict(gp=d.game_pk,ab=d.at_bat_number,ev=d.launch_speed,la=d.launch_angle,man=d.hit_location.fillna(0).astype(int),of=of,y=d.game_year,h2f=[Q.get((a,b),np.nan) for a,b in zip(d.game_year,d.batter)],e=d.events,hit=d.events.isin(['single','double','triple']),err=d.events=='field_error',L=(d.stand=='L')*1,bases=d.on_1b.notna()*1+d.on_2b.notna()*2+d.on_3b.notna()*4,outs=d.outs_when_up,x=(d.hc_x-126)*2.375,z=(205-d.hc_y)*2.375)))
    m=pd.concat(L,ignore_index=True).drop_duplicates(['gp','ab'],keep='last').reset_index(drop=True); m=m.join(J,on=['gp','ab']); m=m.drop(columns=['gp','ab']); m.to_pickle(p); return m
def placed(m,seed=1):   # tracked places spread over their square; an infielder's play with none borrows a like play's
    m=m.copy(); r=np.random.default_rng(seed); i4=m.man.between(3,6); w=dg(m.x,m.z); t=dg(m.tx,m.ty); th=(m.man>=7)|(m.of&(m.man<7)); far=(w-t).abs()>25; m['trk']=np.where(th,m.tx.notna()&~far,i4&(m.pos==m.man)); g=np.where(m.trk,m.tx,m.x),np.where(m.trk,m.ty,m.z); m['px'],m['pz']=g; k=[m.man,m.hit,m.err,m.L,np.digitize(m.ev,[75,90])]
    for _,q in m[i4].groupby([s[i4] for s in k]):
        a,b=q.index[q.trk[q.index]],q.index[~q.trk[q.index]]
        if len(a) and len(b): c=r.choice(a,len(b)); m.loc[b,'px'],m.loc[b,'pz']=m.tx[c].values,m.ty[c].values
    n=i4.values|(th&m.trk).values; m.loc[n,'px']+=r.uniform(-7.5,7.5,n.sum()); m.loc[n,'pz']+=r.uniform(-7.5,7.5,n.sum()); m['g']=dg(m.px,m.pz)
    u=(th&~m.trk); s=np.digitize(w,np.arange(-75,90,15)); sh=(w-t).where(th&m.trk).groupby([m.L,s]).transform('mean').fillna(0); m.loc[u,'g']=(w-sh)[u]; return m   # a through ball no list holds: its written line less the like's mean shift (667's way)
def ours(arm):
    L=[]
    for s in SE: a=np.fromfile(W+'s651/%s-%d.f32'%(arm,s),'f4').reshape(-1,102); k=np.fromfile(W+'s651/%s-%d.f32.kind'%(arm,s),'f4').reshape(-1,12)[:,:1]; L.append(np.c_[a,k,np.full(len(a),s)])
    a=np.concatenate(L).astype(float); a=a[(a[:,5]!=-1)&(a[:,5]!=-3)&(a[:,23]==0)]; o=pd.DataFrame(np.c_[a[:,:24],a[:,102:]],columns='ev la L code who park bases outs caught sp t x y x3 y3 x4 y4 x5 y5 x6 y6 xp yp bunt k y_'.split())
    o['z']=o.pop('y'); o['y']=o.pop('y_'); o['bases']=o.bases.astype(int); o['L']=o.L.astype(int); o['hit']=o.code>=8; o['err']=o.code==7; o['man']=(o.who+1).astype(int); d=a[:,25:102:2]; at=d[:,19]; at=np.where(at<-90,d[:,17],at); at=np.where(at<-90,dg(o.x,o.z),at); r=np.random.default_rng(3); q=np.where(o.man>=7,130.,np.hypot(o.x,o.z)); th=np.where(o.man>=7,at,dg(o.x,o.z)); G=lambda v,a:np.round((v-a)/15)*15+a+r.uniform(-7.5,7.5,len(v)); X,Z=G(q*np.sin(np.radians(th)),7),G(q*np.cos(np.radians(th)),-6.5); o['g']=np.where(o.man<3,th,dg(X,Z)); return o   # ours on the lists' 15 ft squares too
def spots(z,mlb):
    U=np.zeros((2,2,4,2)); h=held(z.bases)
    for l in (0,1):
        for t in (0,1):
            for i,p in enumerate((3,4,5,6)): k=(z.L==l)&(h==t); k=k&(z.pos==p)&z.sx.notna() if mlb else k; x,y=(z.sx[k].mean()+7,z.sy[k].mean()-6.5) if mlb else (z['x%d'%p][k].mean(),z['y%d'%p][k].mean()); U[l,t,i]=dg(x,y),np.hypot(x,y)
    return U
def aside(z,U): V=U[z.L.values,held(z.bases)]; d=np.abs(V[...,1]*np.sin(np.radians(np.clip(z.g.values[:,None]-V[...,0],-85,85)))); i=d.argmin(1); return d.min(1),i+3
def yr(f,d): v=[f(d[d.y==y]) for y in sorted(d.y.unique())]; return np.mean(v),np.std(v,ddof=1)/np.sqrt(len(v)),v
pct=lambda x,q=(10,50,90),f='%.2f':' '.join(f%v for v in np.percentile(x,q)) if len(x) else '-'
