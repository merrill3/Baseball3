# 7b2f28 (697): shared. 695's tables (MLB m, ours o) with this step's columns: MLB's words read into flags (off the pitcher, who ended with it, his error's kind), ours rec28.js's rows. Counts only: no text kept.
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2f26')); from lib26 import *
MEN={'pitcher':1,'catcher':2,'first baseman':3,'second baseman':4,'third baseman':5,'shortstop':6,'left fielder':7,'center fielder':8,'right fielder':9}; RX='('+'|'.join(MEN)+')'
def words():   # the same rows, in the same order, as lib24.mlb()
    p=W+'w28.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    L=[]
    for f in sorted(glob.glob(W+'bip/bip-*.csv')):
        d=pd.read_csv(f,encoding='utf-8-sig',usecols='launch_angle launch_speed des home_team game_pk at_bat_number events'.split()); s=d.des.fillna(''); d=d[d.launch_angle.notna()&d.launch_speed.notna()&(d.launch_angle<10)&~s.str.lower().str.contains('bunt')&(d.home_team!='COL')]; s=d.des.fillna(''); one=s.str.extract(r'^(.*?\. )',expand=False).fillna(s)
        to=s.str.extract(r' to '+RX+r' (?:(?!deflected).)*?deflected by',expand=False).map(MEN); chain=s.str.extract(r'(?:out|play|force out|error)[^.]*?, '+RX,expand=False).map(MEN); nx=s.str.extract(r'(?:out|play), pitcher .*? to '+RX,expand=False).map(MEN); to1=s.str.contains(r'(?:out|play), pitcher .*? to '+RX+r' .*? to first baseman')
        L.append(pd.DataFrame(dict(gp=d.game_pk,ab=d.at_bat_number,ev2=d.launch_speed,offP=s.str.contains('deflected by pitcher'),defl=s.str.contains('deflected by'),to=to,nx=nx,to1=to1,fe=s.str.contains('fielding error by pitcher'),te=s.str.contains('throwing error by pitcher'),ue=s.str.contains('missed catch error by pitcher'))))
    w=pd.concat(L,ignore_index=True).drop_duplicates(['gp','ab'],keep='last').reset_index(drop=True).drop(columns=['gp','ab']); w.to_pickle(p); return w
PC='pe pl pw pc kind base marg pt lost_p clean tb_p t1 thr feet by1 drop_p hd_p arm sx_ sy_'.split()
def both(arm='t6'):
    m=mlb26(); w=words(); assert len(w)==len(m) and (w.ev2.values==m.ev.values).all(); m=m.join(w); o=ours26(arm,m)
    a=np.concatenate([np.fromfile(W+'s28/%s-%d.f32.p'%(arm,s),'f4').reshape(-1,20) for s in SE]).astype(float); assert len(a)==len(o) and (np.abs(a[:,0]-o.ev)<1e-4).all() and (a[:,3]==o.code_).all(); o=o.join(pd.DataFrame(a,columns=PC))
    m['wb']=1.; m['spr']=np.digitize(m.g,[-7,7]); o['spr']=np.digitize(o.g,[-7,7]); f=lambda d:bat(d)*10+d.L*2+held(d.bases); o['w']=mix(m,o,f)
    for d in (m,o): d['es']=np.digitize(d.ev,[50,60,70,80,90,100]); d['lb']=np.digitize(d.la,[-35,-15,0])
    return m,o
ES=['<50','50','60','70','80','90','100+']; LS=['<-35','-35:-15','-15:0','0:10']; SS=['third','middle','first']
def of1000(m,o,fm,fo=None,w='w'):   # MLB, its years, ours, less, error; of 1,000 low balls
    fo=fo or fm; a=rM(m,slice(None),lambda d:fm(d)*1.); b=rO(o,slice(None),(fo(o)*1.).values,o[w].values); return 10*a[0],[10*v for v in a[2]],10*b[0],10*(b[0]-a[0]),10*np.hypot(a[1],b[1]),[10*v for v in b[2]]
def show(r): return '%.1f (%s) %.1f %+.1f (%.1f)'%(r[0],' '.join('%.1f'%v for v in r[1]),r[2],r[3],r[4])
