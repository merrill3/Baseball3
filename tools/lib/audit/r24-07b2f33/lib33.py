# 7b2f33 (702): shared. 700's MLB and ours with rec33.js's rows; each ball's choice replayed with a share of the runner's sprint known or a spread; the nine rows and the misfit; the proof (balls in play a game). Counts only.
import os,sys,json; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2f31')); from lib31 import *; from scipy.optimize import differential_evolution
TAU=.74; AVG=27.5; W1=lambda d:d.went; O2=lambda d:d.out2
def ours33(m,arm): o=ours31(m,arm); a=np.concatenate([np.fromfile(W+'s31/%s-%d.f32.v'%(arm,s),'f4').reshape(-1,5) for s in SE]).astype(float); assert len(a)==len(o); o=o.join(pd.DataFrame(a,columns='is33 v0 seen mar1 lostfc'.split())); o['out2']=o.out2&(o.lostfc==0); o['lostrace']=o.went&~o.out2&(o.flat==0); return o   # a lost race scored FC isn't an out
def proof(arms):   # a game, both clubs: every ball in play (season files, fouls out), and the low balls these readers read (launch under 9.5, no bunts, high parks out, games there out of the count too)
    p=W+'proof33.json'; C=json.load(open(p)) if os.path.exists(p) else {}
    if 'MLB' not in C:
        d=pd.concat([pd.read_csv(f,encoding='utf-8-sig',usecols='game_pk at_bat_number events home_team'.split()) for f in sorted(glob.glob(W+'bip/bip-*.csv'))]); d=d[d.events.notna()].drop_duplicates(['game_pk','at_bat_number']); m=mlb26(); C['MLB']=[len(d)/d.game_pk.nunique(),(m.la<9.5).sum()/d[d.home_team!='COL'].game_pk.nunique(),0]
    for a in arms:
        if a in C: continue
        n=g=f_=k=0
        for s in SE:
            d=pd.concat([pd.read_csv(f,sep='\t',usecols='game_pk inplay foul'.split()) for f in glob.glob(W+'s31/%s-%d/pitches-*.tsv.gz'%(a,s))]); n+=d.inplay.sum(); f_+=(d.inplay.astype(bool)&d.foul.astype(bool)).sum(); g+=d.game_pk.nunique()
            x=np.fromfile(W+'s651/%s-%d.f32'%(a,s),'f4').reshape(-1,102); k+=((x[:,5]!=-1)&(x[:,5]!=-3)&(x[:,23]==0)&(x[:,1]<9.5)).sum()
        C[a]=[n/g,k/(g*28/30),int(f_)]
    json.dump({k:[float(z) for z in v] for k,v in C.items()},open(p,'w')); print('PROOF balls in play a game, all | low ones read: '+'; '.join('%s %.1f | %.1f'%(k,*C[k][:2]) for k in ['MLB']+list(arms))+'; rows in play that are fouls: %d'%sum(C[a][2] for a in arms))
def clock(d,v,v0):   # the game's clockRun
    v0=np.minimum(v0,v); t=d/v+TAU*.8; D=lambda t:v*t-(v-v0)*TAU*(1-np.exp(-t/TAU))
    for _ in range(12): t=t-(D(t)-d)/np.maximum(1e-6,v-(v-v0)*np.exp(-t/TAU))
    return np.where(d<=0,0,t)
def seen(o,k): d=90-o.s0.values; s=o.spd.values; c=lambda v:clock(d,v,o.v0.values); return o.mar.values+c(AVG+k*(s-AVG))-c(s)
def go33(o,form,x):   # chance he throws to second; first, the pitcher and the catcher as played; a wild throw stays wild
    g=o.went.values*1.; q=((o.f31==1)&(o.inf==1)&o.end.isin([4,5,6])).values; bar=x[1]+x[2]*o.td2.values/10
    p=(seen(o,x[0])>bar)*1. if form=='A' else norm.cdf((o.mar.values-bar)/max(x[0],1e-4))
    return np.where(q,p*~o.wild.values,g)
CE=[(p,i) for p in (4,5,6) for i in (0,1)]; cell=lambda d,p,i:(d.end==p).values&(d.ev>=EV[i][0]).values&(d.ev<EV[i][1]).values
CUTS=lambda m:np.nanpercentile(m.r1[m.end.between(3,6)],[33.3,66.7]); four=lambda d:d.end.between(3,6).values
def th(d,rc): return np.where(d.r1.isna(),-1,np.digitize(d.r1,rc)) if 'r1' in d else np.where(d.inf!=1,-1,np.digitize(d.spd,rc))
def val(g,y): return 100*g.mean(),100*se(g.mean(),len(g),[g[y==s].mean() for s in np.unique(y)])
def masks(d,rc): t=th(d,rc); return [cell(d,p,i) for p,i in CE],[[four(d)&(d.ev>=a).values&(d.ev<b).values&(t==j) for j in (0,2)] for a,b in EV]
def nine(d,g,K):   # six levels, three slopes (fast less slow), each with its error
    y=d.y.values; L=[val(g[q],y[q]) for q in K[0]]
    for s,f in K[1]: a,b=val(g[s],y[s]),val(g[f],y[f]); L.append((b[0]-a[0],np.hypot(a[1],b[1])))
    return L
Z9=lambda M,R:[(b[0]-a[0])/np.hypot(a[1],b[1]) for a,b in zip(M,R)]; mis=lambda M,R:sum(z*z for z in Z9(M,R))
