# 7b2f46 (715): one runner on one base a row (MLB's and ours), forced or not; S46's parts of the ball at the bag. Counts only.
import os,sys; H46=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H46+'/../r24-07b2f44'); import lib44; from lib44 import *
G=(('pitcher',(1,)),('corners',(3,5)),('middle',(4,6))); nm46={1:'pitcher',3:'first',4:'second',5:'third',6:'short'}; f0=lambda v:' '.join('%.0f'%x for x in v)
def forced(d,k): return {1:d.on1,2:d.on2&d.on1,3:d.on3&d.on2&d.on1}[k].values.astype(bool)
def runners(d,cols=()):
    L=[]
    for k in (1,2,3):
        x=d[d['on%d'%k].astype(bool)]; z=x[['y','la','who','tc','outs']].copy(); z['b']=k; z['f']=forced(x,k); z['db']=x['db%d'%k].values.astype(bool); z['i']=x.index
        for c in cols: z[c]=x[c+str(k)].values
        L.append(z)
    return pd.concat(L,ignore_index=True)
low=lambda d:d[d.who.isin(INF)&(d.la<25)]
def ours46(a):
    d=ours44(a); x=np.concatenate([np.fromfile(W+'s31/%s-%d.f32.s46'%(a,s),'f4').reshape(-1,18) for s in SE]).astype(float); assert len(x)==len(d)
    for i in range(3):
        for j,c in enumerate('rel fly cov rea cw cd'.split()): d[c+str(i+1)]=x[:,6*i+j]
    return d
def gap(a,b): s,t=sh(a),sh(b); e=np.hypot(s[1],t[1]); return s[0]-t[0],e
def proof46(a='t14'):   # every ball in play a game, both clubs; fouls out
    p=W+'proof46.json'
    if not os.path.exists(p):
        d=pd.concat([pd.read_csv(f,encoding='utf-8-sig',usecols='game_pk at_bat_number events'.split(),low_memory=False) for f in sorted(glob.glob(W+'bip/bip-*.csv'))]); d=d[d.events.notna()].drop_duplicates(['game_pk','at_bat_number']); q=pd.concat([pd.read_csv(f,sep='\t',usecols='game_pk inplay foul'.split()).assign(s=s) for s in SE for f in glob.glob(W+'s31/%s-%d/pitches-*.tsv.gz'%(a,s))])
        json.dump([float(len(d)/d.game_pk.nunique()),float(q.inplay.sum()/q.groupby('s').game_pk.nunique().sum()),int((q.inplay.astype(bool)&q.foul.astype(bool)).sum())],open(p,'w'))
    print('PROOF balls in play a game: MLB %.1f; %s %.1f; of them fouls %d'%(lambda v:(v[0],a,v[1],v[2]))(json.load(open(p))))
