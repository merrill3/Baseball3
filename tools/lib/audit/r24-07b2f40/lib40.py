# 7b2f40 (709): shared. 708's rows of first base (first only, under two outs, catches out) for MLB and an arm, with rec40.js's times; each ball replayed as chances under the levers. Counts only.
import os,sys; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_+'/../r24-07b2f37'); from lib37 import *
NR='mA m1 c1 c2 tbF tA trnA flA cvA av t1 trnB flB cvB rt D1 D2 wld chz tried got zz'.split(); K=['himself, one','feed, one','second first, one','second first, two','himself then second','error','nobody else out']; SH=B2[1]/2
_m=None
def mlb40():   # 708's words() flags, his rows
    global _m
    if _m is not None: return _m
    p=W+'m39.pkl'
    if os.path.exists(p): m=pd.read_pickle(p)
    else:
        m=mlb36(); L=[]
        for f in sorted(glob.glob(W+'bip/bip-*.csv')):
            d=pd.read_csv(f,encoding='utf-8-sig',usecols='launch_angle launch_speed des home_team game_pk at_bat_number'.split()); s=d.des.fillna('').str.lower(); d=d[d.launch_angle.notna()&d.launch_speed.notna()&(d.launch_angle<10)&~s.str.contains('bunt')&(d.home_team!='COL')]; s=d.des.fillna('').str.lower(); q=s.str.extract(r'(pitcher|catcher|first baseman|second baseman|shortstop|third baseman)')[0]
            L.append(pd.DataFrame(dict(gp=d.game_pk,ab=d.at_bat_number,ev5=d.launch_speed,st=q.values,toP=s.str.contains('to pitcher').values,to2=s.str.contains('to second baseman').values,e3=s.str.contains('error by first baseman').values,t3=s.str.contains('throwing error by first baseman').values)))
        x=pd.concat(L,ignore_index=True).drop_duplicates(['gp','ab'],keep='last').reset_index(drop=True).drop(columns=['gp','ab']); assert len(x)==len(m) and (x.ev5==m.ev).all(); m=m.join(x); m.to_pickle(p)
    m['d1']=np.hypot(m.px-SH,m.pz-SH); _m=m; return m
def hisM(st=1):
    m=mlb40(); m=m[(m.bases==st)&(m.outs<2)&(m.end==3)&~m.air].copy(); ge=m.e=='field_error'; f1=m.e=='field_out'
    m['k']=np.select([m.turn&(m.men==2),m.turn&(m.men!=2),ge,m.out2,f1&(m.men==1),f1],[4,3,5,2,0,1],6); return m[m.d1.notna()]
def our40(arm):
    o=ours37(mlb26(),arm); a=np.concatenate([np.fromfile(W+'s31/%s-%d.f32.r'%(arm,s),'f4').reshape(-1,22) for s in SE]).astype(float); q=np.concatenate([np.fromfile(W+'s31/%s-%d.f32.q'%(arm,s),'f4').reshape(-1,10) for s in SE]).astype(float); assert len(a)==len(o)==len(q)
    return o.join(pd.DataFrame(a,columns=NR)).join(pd.DataFrame({'q0':q[:,0],'qc':q[:,1]}))
def hisO(o,st=1):
    o=o[(o.bases==st)&(o.outs<2)&(o.end==3)&~o.air].copy(); o['d1']=np.hypot(o.gx-SH,o.gz-SH); d=np.hypot(o.x-SH,o.z-SH); er=(o.code==7)|((o.flat!=0)&~o.out2)
    o['k']=np.select([o.turn&(o.cb==1),o.turn,er,o.out2,o.out1&(d<22),o.out1],[4,3,5,2,0,1],6); return o
def sh(d,q):
    q=np.asarray(q)*1.; p=q.mean(); ys=sorted(d.y.unique()); v=[q[d.y.values==y].mean() for y in ys if (d.y==y).any()]; return 100*p,100*max(np.sqrt(max(1e-4,p*(1-p))/len(q)),np.std(v,ddof=1)/np.sqrt(len(v))),[100*x for x in v]
G2=lambda d:d.k.isin([2,3]); HB=lambda d:d.k.isin([0,4]); BD=[(0,15),(15,30),(30,45)]; EV3=[(0,75),(75,90),(90,200)]
FAIL_=.0418
def paper(o,at=.45,per=0,by=None,tag=None,late=0,choose=False,sd=.3):   # chances: second chosen, the seven kinds (his misplay's own error is left in "nobody else")
    g=lambda c:o[c].values; close=lambda d:np.where(d>-.25,lo(d),0)
    bar=at+per*(0 if by is None else g(by)/10); pas=norm.cdf((g('mA')-bar)/sd)
    fA=np.maximum(g('tA')+np.maximum(.2,g('trnA'))+late+g('flA'),g('cvA')); pA=lo(g('mA'))*(1-FAIL_)*(1-g('av'))*close(g('tbF')-fA)
    pB=np.zeros(len(o))
    if tag is not None: pB=np.where(g('c1')==1,lo(g('m1'))*close(g('rt')-np.maximum(g('t1')+np.maximum(.2,g('trnB'))+g('flB'),g('cvB'))-tag),0)
    go=pas
    if choose: go=np.where((g('m1')>0)&(pB>pA),0,pas); go=np.where((g('m1')<=0)&(g('mA')>g('m1')),1.,go)
    rel=lambda t,tr,l,f,c,e:close(e[:,None]-np.maximum(t[:,None]+np.maximum(.2,tr[:,None]+TS*Zn)+l+f[:,None],c[:,None])).mean(1)
    car2=g('c2')==1; oA=lo(g('mA'))*np.where(car2,1,1-FAIL_); dA=oA*(1-g('av'))*rel(g('tA'),g('trnA'),late,g('flA'),g('cvA'),g('tbF'))
    c=g('c1')==1; o1=lo(g('m1'))*np.where(c,1,1-g('wld'))
    dB=0*o1
    if tag is not None: dB=np.where(c,lo(g('m1'))*close(g('rt')[:,None]-tag-np.maximum(g('t1')[:,None]+np.maximum(.2,g('trnB')[:,None]+TS*Zn)+g('flB')[:,None],g('cvB')[:,None])).mean(1),0)
    n=1-go; return dict(go=go,himself=n*np.where(c,o1-dB,0),feed=n*np.where(c,0,o1),one=go*(oA-dA),two=go*dA,hts=n*dB)
def rows5(o,P):   # the five pinned rows on paper
    s=P['one']+P['two']; d=o.d1.values; r=[100*s[(d>=a)&(d<b)].mean() for a,b in BD]; h=P['himself']+P['hts']; return np.array(r+[100*P['hts'].sum()/max(1e-9,h.sum()),100*P['two'].sum()/s.sum()])
def pins(M): x=[sh(z,G2(z)) for z in (M[(M.d1>=a)&(M.d1<b)] for a,b in BD)]; h=M[HB(M)]; s=M[G2(M)]; return x+[sh(h,h.k==4),sh(s,s.k==3)]
