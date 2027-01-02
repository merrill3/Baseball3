# 7b2f58 (748): the race from the catch (plan.md). Counts only; 742's rows, where the ball was caught, the model and its five numbers set one after the other.
import sys,os,glob; HD58=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HD58+'/../r24-07b2f54/doubled'); import lib54d; from lib54d import *
from scipy.stats import norm as N_; from scipy.optimize import brentq
def tell(name):
    f=open(HD58+'/out/'+name,'w'); return lambda *a:(print(*a,file=f,flush=True),print(*a))
polar=lambda r,a:np.array([r*np.sin(np.radians(a)),r*np.cos(np.radians(a))])
BAG={1:np.array([63.64,63.64]),2:np.array([0,127.28]),3:np.array([-63.64,63.64])}
mid=lambda *q:(polar(*q[0])+polar(*q[1]))/2   # Savant's spots (BALL.spots, left and right batters), averaged
SPOT=dict(empty={3:mid((124.6,37.89),(113.6,29.62)),4:mid((148,19.59),(153,10)),5:mid((124,-24.12),(122.1,-36.63)),6:mid((152.9,-4.72),(148.2,-18.51))},
 first={4:mid((143.4,19.87),(149.1,10)),5:mid((121.6,-24.14),(119,-36.68)),6:mid((149.8,-4.39),(144.9,-17.54))},
 other={3:mid((116.5,37.92),(108.1,30.5)),4:mid((142.7,19.23),(146.5,10)),5:mid((109.9,-30.44),(116.7,-36.66)),6:mid((146.7,-4.9),(143.1,-18.01))})
A_,VM=20.,26.; run_=lambda d:np.where(d<=VM*VM/(2*A_),np.sqrt(2*np.maximum(d,0)/A_),VM/A_+(d-VM*VM/(2*A_))/VM)
LEAD={1:16.0,2:19.5,3:17.0}; EX={k:float(run_(np.array(LEAD[k]))-run_(np.array(LEAD[1]))) for k in LEAD}; ARM,READ=110.,.4; HOLD=(1,5)
def load():
    m=low(rows()).copy()
    q=pd.concat([pd.read_csv(f,encoding='utf-8-sig',usecols='game_pk at_bat_number events hc_x hc_y'.split(),low_memory=False) for f in sorted(glob.glob(W+'bip/bip-*.csv'))]); q=q[q.events.notna()].drop_duplicates(['game_pk','at_bat_number'],keep='last')
    n=len(m); m=m[[x for x in m.columns if x not in ('hc_x','hc_y')]].merge(q[['game_pk','at_bat_number','hc_x','hc_y']],left_on=['gp','ab'],right_on=['game_pk','at_bat_number'],how='left'); assert len(m)==n
    a=np.arctan2(m.hc_x-125.42,198.27-m.hc_y); m['x'],m['yy']=m.ft*np.sin(a),m.ft*np.cos(a); m['miss']=m.x.isna()
    for c in ('x','yy'): m[c]=m[c].fillna(m.groupby('who')[c].transform('median'))
    m['tc']=m.tc.fillna(m.tc.median()); own=(m.men==1)|((m.men>1)&(m['last']==m.who)); m['own1']=m.db1&own; m['thr1']=m.db1&~own; m['any']=m.db1|m.db2|m.db3
    return geo(m)
def geo(m):   # feet to each bag; the covering man's arrival after the catch
    who,st=m.who.astype(int).values,m.st.values
    for k in (1,2,3):
        m['D%d'%k]=np.hypot(m.x-BAG[k][0],m.yy-BAG[k][1]); t=np.full(len(m),np.inf)
        for i in range(len(m)):
            S=SPOT['empty' if st[i]==0 else 'first' if st[i]==1 else 'other']; w=who[i]
            if k==1: d=None if w==3 else 0. if st[i] in HOLD else np.hypot(*(S[3]-BAG[1]))
            elif k==2: d=min(np.hypot(*(S[j]-BAG[2])) for j in (4,6) if j!=w)
            else: d=np.hypot(*(S[5 if w!=5 else 6]-BAG[3]))
            if d is not None: t[i]=0 if d==0 else READ+float(run_(np.array(d)))
        m['C%d'%k]=t-m.tc.values
    m['deep']=((m.ev>=90)&(m.ft>=150)&m.on2&~m.on1).astype(float); m['forc']=(m.on1&m.on2)*np.clip((17-m.la)/7,0,1); return m
def chance(m,P,parts=False):   # P = sd,W,b,g,f
    sd,w,b,g,f=P; p=np.zeros((len(m),3)); own=np.zeros((len(m),3),bool)
    for k in (1,2,3):
        D=m['D%d'%k].values; o=run_(D); t=np.maximum(b+D/ARM,m['C%d'%k].values); back=w+EX[k]+((g*m.deep.values+f*m.forc.values) if k==2 else 0); own[:,k-1]=o<=t; p[:,k-1]=np.where(m['on%d'%k],N_.cdf((back-np.minimum(o,t))/sd),0)
    best=p.argmax(1); q=np.where(np.arange(3)[None,:]==best[:,None],p,0); return (q,own,p) if parts else q
def solve(fn,a,b):
    fa,fb=fn(a),fn(b)
    return brentq(fn,a,b,xtol=1e-4) if fa*fb<0 else (a if abs(fa)<abs(fb) else b)
def fit(m,sd=None):
    F=m[m.st==1]; B1=F[F.who==3]; note=''
    o=run_(B1.D1.values); nr=B1.D1.values<=np.median(B1.D1.values); a,b_=[(B1.own1.values[z].sum()+.5)/(z.sum()+1) for z in (nr,~nr)]; e=np.sqrt(a*(1-a)/nr.sum()+b_*(1-b_)/(~nr).sum()); dt=o[~nr].mean()-o[nr].mean(); dz=N_.ppf(a)-N_.ppf(b_)
    if sd is None: ok=a-b_>e; sd=dt/dz if ok else .35
    else: ok=None
    w=solve(lambda x:N_.cdf((x-o)/sd).mean()-B1.own1.mean(),-4,8)
    Q=F[F.who==1]; b=solve(lambda x:chance(Q,(sd,w,x,0,0))[:,0].mean()-Q.thr1.mean(),-4,8)
    d=m[(m.st==2)&~m.full&(m.tc>=1.2)&(m.ft>=168)]; g=solve(lambda x:chance(d,(sd,w,b,x,0))[:,1].mean()-d.db2.mean(),-6,8)
    L=m[(m.la<10)&m.on2]; y,n=L[L.on1],L[~L.on1]; gap=y.db2.mean()-n.db2.mean(); n0=chance(n,(sd,w,b,g,0))[:,1].mean(); f=solve(lambda x:chance(y,(sd,w,b,g,x))[:,1].mean()-n0-gap,-6,8)
    return (sd,w,b,g,f),dict(near=100*a,far=100*b_,e=100*e,dt=dt,read=ok)
def judge(m):   # name, rows, column(s)
    F,S=m[m.st==1],m[m.st==2]; s=S[~S.full&(S.tc>=1.2)]; T12=m[m.st==3]
    return [('1 first only, under .8 s',F[F.tc<.8],'db1'),('2 first only, .8 to 1.2',F[(F.tc>=.8)&(F.tc<1.2)],'db1'),('3 first only, over 1.2',F[F.tc>=1.2],'db1'),('4 first only, second baseman',F[F.who==4],'db1'),('5 first only, short',F[F.who==6],'db1'),('6 first only, third baseman',F[F.who==5],'db1'),
     ('7 second only, over 1.2, near',s[s.ft<154],'db2'),('8 second only, under 1.2',S[S.tc<1.2],'db2'),('9 third only',m[m.st==4],'db3'),('10 first+second, at first',T12,'db1'),('11 first+second, at second, 10 to 25',T12[T12.la>=10],'db2'),('12 first+second, 1B own foot',T12[T12.who==3],'own1'),('13 first+third, at first',m[m.st==5],'db1'),('14 full, any base',m[m.st==7],'any'),('15 count a season',m,'any')]
def ours(d,P,k):
    q,own,_=chance(d,P,True); return q.sum(1) if k=='any' else q[:,0]*own[:,0] if k=='own1' else q[:,int(k[2])-1]
