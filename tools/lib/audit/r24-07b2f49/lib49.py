# 7b2f49 (718): shared. Throws and their length, MLB's and ours, by plan.md's counting rule. Counts only, no play's words.
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2f47')); from lib47 import *
LB_=[0,45,60,75,90,105,120,135,999]; LN=['<45','45-60','60-75','75-90','90-105','105-120','120-135','135+']; F4=(3,4,5,6); FX=63.64
def mlb49():   # mlb38 with: air, out he finished himself (the words name no second man)
    p=W+'m49.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    m=mlb38(); L=[]; pat='|'.join(POSW)
    for f in sorted(glob.glob(W+'bip/bip-*.csv')):
        d=pd.read_csv(f,encoding='utf-8-sig',usecols='launch_angle launch_speed des home_team game_pk at_bat_number'.split()); s=d.des.fillna('').str.lower(); d=d[d.launch_angle.notna()&d.launch_speed.notna()&(d.launch_angle<10)&~s.str.contains('bunt')&(d.home_team!='COL')]; s=d.des.fillna('').str.lower()
        L.append(pd.DataFrame(dict(gp=d.game_pk,ab=d.at_bat_number,ev6=d.launch_speed,nmen=s.str.count(r'\b(?:'+pat+r')\b'))))
    x=pd.concat(L,ignore_index=True).drop_duplicates(['gp','ab'],keep='last').reset_index(drop=True).drop(columns=['gp','ab']); assert len(x)==len(m) and (x.ev6==m.ev).all(),'rows differ'
    m=m.join(x); m['ln']=np.hypot(m.x-FX,m.z-FX); m['tl']=np.where(m.pos==m.man,np.hypot(m.tx-FX,m.ty-FX),np.nan); m['home_ft']=np.hypot(m.x,m.z); m.to_pickle(p); return m
def thrM(m):   # nobody on, had, a throw; wild
    d=m[(m.bases==0)&m.end.between(1,6)&(m.end!=2)&~m.air]; own=~d.hit&~d.err&(d.nmen<2); d=d[~own&~(d.err&(d.cls==2))].copy(); d['wild']=d.err&(d.cls==1); return d
def scaled(d):   # the tracked ones, wild and other apart, by man up to all of his throws
    t=d[d.tl.notna()].copy(); k=['end','wild']; n=d.groupby(k).size()/t.groupby(k).size(); t['w']=[n[(a,b)] for a,b in zip(t.end,t.wild)]; t['len']=t.tl; return t
PC='pe pl pw pc kind base marg pt lost_p clean tb_p t1 thr_ft ran_ft by1 drop_p hd_p cho sx_ sy_'.split()   # rec28's row: thr_ft to first, cho the base chosen (0: none, a catch)
def more(o,a): x=np.concatenate([np.fromfile(W+'s31/%s-%d.f32.p'%(a,s),'f4').reshape(-1,20) for s in SE]).astype(float); assert len(x)==len(o) and (np.abs(x[:,0]-o.ev)<1e-3).all(),'rows differ'; return o.join(pd.DataFrame(x,columns=PC))
def load49(A): M,O=load(A); return M,{a:more(o,a) for a,o in O.items()}
def thrO(o):
    d=o[(o.bases==0)&o.qm.isin([1,3,4,5,6])&(o.cho==1)&(o.thr_ft>=22)]; d=d[~((d.code==7)&(d.el==1))].copy(); d['end']=d.qm; d['wild']=(d.code==7)&(d.qE==1); d['len']=d.thr_ft; d['w']=1.; return d
def rt(d,cells):   # [(n, of 100, error)] a cell, years in the error
    R=[]
    for c in cells:
        q=d[c]; n=len(q); W_=q.w.sum(); p=(q.w*q.wild).sum()/max(W_,1e-9); v=[(z.w*z.wild).sum()/max(z.w.sum(),1e-9) for _,z in q.groupby('y')]
        k=(q.wild).sum(); e=p/np.sqrt(k) if k else 1/max(n,1); R.append((n,100*p,100*max(e,np.std(v,ddof=1)/np.sqrt(len(v)) if len(v)>1 else 0),[100*z for z in v]))
    return R
