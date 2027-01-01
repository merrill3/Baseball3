# 7b2f45 (714): shared. MLB's and t14's ground balls with first only, under two outs; who had the throw at second; t14's relays replayed under other turns and flips. Counts only.
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2f40')); from lib40 import *
PIV_,BACK_,FAIL2,FLIP=.5942,.0047,.0418,1.07; OWNT={4:.66,6:.46}; WMAX=1.
def mlb45():   # adds the first two men MLB names in the play (kept as numbers)
    p=W+'m45.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    m=mlb40(); L=[]; C=dict(zip(['pitcher','catcher','first baseman','second baseman','third baseman','shortstop'],range(1,7)))
    for f in sorted(glob.glob(W+'bip/bip-*.csv')):
        d=pd.read_csv(f,encoding='utf-8-sig',usecols='launch_angle launch_speed des home_team game_pk at_bat_number'.split()); s=d.des.fillna('').str.lower(); d=d[d.launch_angle.notna()&d.launch_speed.notna()&(d.launch_angle<10)&~s.str.contains('bunt')&(d.home_team!='COL')]; s=d.des.fillna('').str.lower()
        t=s.str.extract(r'^.*?(pitcher|catcher|first baseman|second baseman|shortstop|third baseman).*?\bto (pitcher|catcher|first baseman|second baseman|shortstop|third baseman)')
        L.append(pd.DataFrame(dict(gp=d.game_pk,ab=d.at_bat_number,ev6=d.launch_speed,m2=t[1].map(C).fillna(0).values)))
    x=pd.concat(L,ignore_index=True).drop_duplicates(['gp','ab'],keep='last').reset_index(drop=True).drop(columns=['gp','ab']); assert len(x)==len(m) and (x.ev6==m.ev).all(); m=m.join(x); m.to_pickle(p); return m
def M_(): m=FD(mlb45()).copy(); m["went"]=m.went&~((m.end==3)&m.turn&(m.men==2)); m['piv']=np.where(m.self,0,m.m2); m['two']=m.turn&m.out2&~((m.end==3)&(m.men==2)); return m
def O_(arm='t14'):
    p=W+'o45-%s.pkl'%arm
    if os.path.exists(p): return pd.read_pickle(p)
    o=FD(our40(arm)).copy().reset_index(drop=True); o['two']=o.turn&(o.cb==2); o['rl']=(o.tball>0)&(o.ch==2)&o.chose&(o.flat==0)
    o['mr']=np.where(o.rl,o.tb-o.t1b,np.nan); o['wait']=np.clip(o.cv*-1+o.rdy+o.fl,0,WMAX); o.to_pickle(p); return o
def rel(t,tu,l,f,c,b): x=t[:,None]+np.maximum(.2,tu[:,None]+TS*Zn-l[:,None])+f[:,None]; d=b[:,None]-np.maximum(x,c[:,None]); return np.where(d>-.25,lo(d),0).mean(1)
def replay(o,flip=(FLIP,FLIP),near=0.,lev=0.,k=0.,off=0.,both=0.,bup=0.,arr=0.):   # chance of two; of going; himself. near: s per 10 ft shorter than 30; lev: every feed; k: per s waited; off: every relay (part 1)
    g=lambda c:o[c].values.astype(float); e=o.end.values; n=len(o); two=o.two.values*1.; go=o.went.values*1.; him=o.self.values*1.
    adj=lambda w,d:lev+near*np.maximum(0,30-d)/10+NB(d)-k*np.clip(w,0,WMAX)
    NB=lambda d:0.
    nb=(both+bup*(g('up_')-2))*np.maximum(0,30-g('td2'))/10   # form d, after rows were seen: both ways near the bag (bup: by when he has the ball)
    q=(g('is37')==1)&(o.inf.values==1); f=np.where(e==4,flip[0],flip[1]); up=g('nup'); r0=up+np.maximum(.3,g('xf')-.253)+.55*g('ran_'); nr=np.maximum(up+f,np.where(g('nrdy')>up+FLIP+1e-3,g('nrdy'),r0))
    land=nr+g('nfl')-arr; tC=g('tC')-arr; tF=np.maximum(land,g('ncv')); wt=land-g('ncv'); d2=g('td2')
    trn=PIV_+BACK_*g('bf')+adj(wt,d2)+off+nb; own=np.where(e==4,OWNT[4],OWNT[6])+off+nb; mid=lambda t,tu,l,f_,c:np.maximum(t+np.maximum(.2,tu-l)+f_,c)
    rC=mid(tC,own,g('lC'),g('fC'),g('cC')); rF=mid(tF,trn,g('lF'),g('fF'),g('cF')); sC,sF=g('see7')-tC,g('see7')-tF
    fed=tF<tC; kk=(sC>g('ask'))&(sF>g('ask')); fed=np.where(kk,(rF<rC)|((rF==rC)&fed),fed).astype(bool)
    G=np.where(fed,sF,sC)>g('ask'); wC=lo(g('rt7')-tC); wF=lo(g('rt7')-tF)*(1-FAIL2)
    DP=G*np.where(fed,wF*(1-g('aF'))*rel(tF,trn,g('lF'),g('fF'),g('cF'),g('tb7')),wC*(1-g('aC'))*rel(tC,own,g('lC'),g('fC'),g('cC'),g('tb7')))
    two=np.where(q,DP,two); go=np.where(q,G,go); him=np.where(q,G*~fed,him)
    b=(e==3)&o.mA.notna().values; z=o[b].copy(); z['trnA']=z.trnA+adj((z.rdy+z.fl-z.cv).values,z.D2.values)+off+nb[b]; P=paper(z,at=.9627,per=-.2209,by='D1',tag=.0759,late=.0688,choose=True); two[b]=P['two']; go[b]=P['go']
    r=(~q)&(~b)&o.rl.values; z=o[r]; two[(~q)&(~b)]=0; av=.0112
    h=lambda c:z[c].values.astype(float); tu=h('turnlen')-0; base=PIV_+BACK_*h('back'); late=np.where(z.end.values==1,.295,0)
    w=(z.rdy+z.fl-z.cv).values; two[r]=(1-av)*rel(h('tball')+late,base+adj(w,h('td'))+off+nb[r],h('prel'),h('fly'),h('cov1'),h('tb')); return two,go,him,q
SP=[('under 75',0,75),('75-90',75,90),('90 up',90,200)]; FT=[('under 15',0,15),('15-30',15,30),('30-45',30,45),('45 up',45,999)]
def sel(d,p=None,e=(0,200),f=(0,999)): k=(d.ev>=e[0])&(d.ev<e[1])&(d.d2>=f[0])&(d.d2<f[1]); return (k&(d.end.isin(p) if isinstance(p,(list,tuple)) else d.end==p if p else d.end.isin([1,3,4,5,6]))).values
v_=lambda d,x:sh(d,np.asarray(x)) if len(d)>20 else (np.nan,np.nan,[])
