# 7b2g13 (757): shared: the loader (755's reader with the game kept), the cells that borrow, every row. Counts and fitted numbers only. Run with python3 -I -B -W ignore.
import sys,os,glob,numpy as np,pandas as pd; from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2g12'); import lib755 as L5
W=os.environ.get('W757','/root/w'); YS=(2024,2025,2026); ST=np.arange(-8,9,2); KN=L5.KN; NC=1512; PQ=(25,50,75,90)
LC4=((-99,-20,'under -20'),(-20,25,'-20 to 25'),(25,50,'25 to 50'),(50,99,'50 up')); HC=((25,32),(32,40),(40,50),(50,99)); SC=((-99,-20),(-20,0),(0,10),(10,18),(18,25),(25,32),(32,40),(40,50),(50,99))
GS='ABCDEF'
def names():
    r=[]
    for t in ('fair','foul 25 up'): r+=[('A',t,'%+d'%s) for s in ST]
    for t in ('fair','foul 25 up'): r+=[('A',t,'%s %+d'%(k,s)) for k in KN for s in (-4,0,4)]
    for t in ('turn SD','turn middle half'): r+=[('B',t,'%+d'%s) for s in ST]
    r+=[('C','squared up of 100 fouls','all')]+[('C','foul speed '+l[2],'%dth'%p) for l in LC4 for p in PQ]
    r+=[('D','speed %dth'%p,'%+d'%s) for p in PQ for s in ST]
    r+=[('E','fair 95 up a game','%d to %d'%h if h[1]<99 else '%d up'%h[0]) for h in HC]+[('E','fair launch of 100','%d to %d'%h if -99<h[0] and h[1]<99 else ('under -20' if h[0]==-99 else '50 up')) for h in SC]
    r+=[('F','d in cells',t) for t in ('SD','10th','50th','90th')]+[('F','mph an inch',t) for t in ('all','inside','fast 93 up')]+[('F','d and direction',t) for t in ('correlation','mph for 10 deg')]
    return r
NM=names(); G=np.array([r[0] for r in NM]); NR=len(NM)
def _rd(f): d=pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=L5.UC); d['bunt']=d.des.fillna('').str.lower().str.contains('bunt'); return d.drop(columns='des')
def theirs():   # 755's reader line for line, with the game's number
    p=W+'/m757.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    L=[]; K3=L5.K3
    with Pool(4) as P:
        for j,k in ((2,'bip'),(1,'foul'),(0,'miss')): d=pd.concat(P.map(_rd,sorted(glob.glob(W+'/%s/%s-*.csv'%(k,k)))),ignore_index=True).drop_duplicates(K3); L.append((d[~d.bunt] if j==2 else d[d.description=='foul'] if j==1 else d).assign(res=j))
    d=pd.concat(L,ignore_index=True).drop_duplicates(K3); d=d[d.home_team!='COL'].reset_index(drop=True); R=(d.stand=='R').values; s=np.where(R,-1.,1.); pt=d.pitch_type.fillna('').replace({'KC':'CU','CS':'CU','SV':'ST'})
    m=pd.DataFrame(dict(y=d.game_year.astype(int),gm=pd.factorize(d.game_pk)[0],odd=(d.game_pk%2).astype(int),who=pd.factorize(d.batter)[0],mph=d.release_speed,ins=d.plate_x*s,z=d.plate_z,bs=d.bat_speed,dep=d.intercept_ball_minus_batter_pos_y_inches,aa=d.attack_angle,ad=-d.attack_direction,la=d.launch_angle,ev=d.launch_speed,st=d.strikes,res=d.res))
    m['kind']=np.where(pt.isin(['FF','SI','FC']),0,np.where(pt.isin(['CH','FS','FO','SC']),2,1)); m['unit']=m.who*2+R; m.to_pickle(p); return m
def own(q,floor=50,season=True,noise=0,seed=1):   # every swing kept; d is nan where there is none
    q=q.reset_index(drop=True); bs=q.bs.values+(np.random.default_rng(seed).normal(0,noise,len(q)) if noise else 0); ok=np.isfinite(bs)&q[['ins','mph','z']].notna().all(axis=1).values&(bs>=floor)
    u=pd.factorize(q.unit*10000+(q.y if season else 0))[0]; n=np.bincount(u,ok); mu=np.bincount(u,np.where(ok,bs,0))/np.maximum(n,1); q=q.assign(bs=bs); q['d']=np.where(ok&(n[u]>=50),bs-mu[u],np.nan); return q
def cuts(M): t=M[touched(M,9)]; return np.percentile(t.z.values,[100/6*i for i in range(1,6)]),np.percentile(t.ins.values,[100/3,200/3])
def touched(q,lim): return ((q.res>0)&q.dep.notna()&q.ad.notna()&(q.d.abs()<=lim)).values
def setup(q,cut):   # cell, step
    z=np.digitize(q.z.values,cut[0]); x=np.digitize(q.ins.values,cut[1]); dp=np.digitize(q.dep.values,np.arange(12,49,3)); q['cell']=((q.kind.values*14+dp)*2+(q.st.values>=2))*18+z*3+x; q['s']=np.clip(np.round(q.d.fillna(0).values/2),-4,4).astype(int)+4; return q
_c=np.arange(NC); _x=_c%3; _z=_c//3%6; _t=_c//18%2; _d=_c//36%14; _k=_c//504
LV=np.stack([pd.factorize(a)[0] for a in (_c,_c//3,(_c//18)*3+_z//2,_c//18,_k*14+_d,_k*7+_d//2,_k)]); LN=('full','side let go','height thirds','height let go','strikes let go','depth 6 in','kind only')
def borrow(cs,subs,least=5,steps=9):   # the first width at which every set in subs holds `least` balls, by step and cell; a group number for each
    out=np.full((steps,NC),-1); 
    for l in range(7):
        ok=np.ones((steps,NC),bool)
        for c,s in subs: n=np.zeros((steps,LV[l].max()+1)); np.add.at(n,(s,LV[l][c]),1); ok&=n[:,LV[l]]>=least
        out=np.where((out<0)&ok,l,out)
    return np.where(out<0,6,out)
class Hold:   # one mix for all steps; a ball's weight = the mix of every cell that reads its group / the group's count
    def __init__(s,lev,mix): s.lev=lev; s.mix=mix; s.need=[[np.bincount(LV[l][s.lev[j]==l],mix[s.lev[j]==l],LV[l].max()+1) for l in range(7)] for j in range(len(lev))]
    def w(s,c,st,m):   # m: a ball's count (1, or its game's count in a resample)
        w=np.zeros(len(c))
        for l in range(7):
            g=LV[l][c]*len(s.lev)+st; n=np.bincount(g,m,(LV[l].max()+1)*len(s.lev)); nd=np.stack([a[l] for a in s.need],1).ravel(); w+=(nd/np.maximum(n,1e-9))[g]
        w*=m; t=np.bincount(st,w,len(s.lev)); return w/np.maximum(t,1e-12)[st]
def wq(v,w,ps):   # v sorted
    c=np.cumsum(w); return [v[min(np.searchsorted(c,p/100*c[-1]),len(v)-1)] for p in ps]
def fe(x,y,c,m):
    n=np.maximum(np.bincount(c,m),1e-9); a=x-(np.bincount(c,m*x)/n)[c]; b=y-(np.bincount(c,m*y)/n)[c]; return (m*a*b).sum(),(m*a*a).sum(),(m*b*b).sum()
class Side:   # one sample's balls laid out once; rows(m) for any count a game
    def __init__(s,q,hold):
        s.hold=hold; s.ng=int(q.gm.max())+1; s.gy=q.groupby('gm').y.first().reindex(range(s.ng)).values; s.go=q.groupby('gm').odd.first().reindex(range(s.ng)).values if 'odd' in q else np.zeros(s.ng)
        ar=lambda t,cs:{c:t[c].values for c in cs.split()}
        t=q[touched(q,9)]; t=t.assign(u=t.la-t.aa); s.t=ar(t,'gm cell s kind res la ev u'); s.ev=np.argsort(s.t['ev'],kind='stable'); s.un=(s.t['res']==1)&(np.isnan(s.t['la'])|np.isnan(s.t['ev']))
        f=q[q.res==1]; s.f=ar(f,'gm la ev bs mph'); s.fo=np.argsort(s.f['ev'],kind='stable'); b=q[q.res==2]; s.b=ar(b,'gm la ev')
        a=q[touched(q,999)]; s.a=ar(a,'gm cell d ad dep kind mph ins st z'); s.q=q
    def rows(s,m,way=1):
        r=[]; t=s.t; mm=m[t['gm']].astype(float); w=s.hold['all'].w(t['cell'],t['s'],mm); st=t['s']; un=s.un; foul=t['res']==1; rf=foul&~un
        def fix(w,key,n): a=np.bincount(key,w*un,n); b=np.bincount(key,w*rf,n); return np.where(un,0,w*np.where(rf,1+(a/np.maximum(b,1e-12))[key],1))
        key=st*3+t['kind']; w2=fix(w,key,27) if way==2 else w; fh=rf&(t['la']>=25)
        r+=list(100*np.bincount(st,w*(t['res']==2),9))+list(100*np.bincount(st,w2*fh,9)); fa,hi=[],[]
        for k in range(3): i=t['kind']==k; x=s.hold[k].w(t['cell'][i],st[i],mm[i]); y=t['res'][i]==2; fa+=list(100*np.bincount(st[i],x*y,9)[[2,4,6]]); un_=un[i]; a=np.bincount(st[i],x*un_,9); b=np.bincount(st[i],x*rf[i],9); x2=x*(1+(a/np.maximum(b,1e-12)))[st[i]] if way==2 else x; hi+=list(100*np.bincount(st[i],x2*fh[i],9)[[2,4,6]])
        r+=fa+hi; i=np.isfinite(t['u'])&(mm>0); g=s.grp[i]; u=t['u'][i]; mi=mm[i]; n=np.bincount(g,mi); mu=np.bincount(g,mi*u)/np.maximum(n,1e-9); e=(u-mu[g])*np.sqrt(n/np.maximum(n-1,1))[g]; x=np.where(n[g]>1.5,w2[i],0); si=st[i]
        r+=list(np.sqrt(np.bincount(si,x*e*e,9)/np.bincount(si,x,9))); o=np.argsort(e); 
        for j in range(9): k=o[si[o]==j]; a=wq(e[k],x[k],(25,75)); r.append(a[1]-a[0])
        f=s.f; mf=m[f['gm']].astype(float); rd=np.isfinite(f['ev'])&np.isfinite(f['la']); tr=np.isfinite(f['bs'])&(f['bs']>=50); sq=rd&tr&(f['ev']>=.8*(1.23*np.nan_to_num(f['bs'])+.2116*f['mph'])); r.append(100*(mf*sq).sum()/(mf*(tr&(rd|(way==2)))).sum())
        for lo,hi_,_ in LC4: k=s.fo[(rd&(f['la']>=lo)&(f['la']<hi_))[s.fo]]; r+=wq(f['ev'][k],mf[k],PQ)
        D=[]; ok=np.isfinite(t['ev'])&np.isfinite(t['la'])
        for j in range(9): k=s.ev[(ok&(st==j))[s.ev]]; D.append(wq(t['ev'][k],w2[k],PQ))
        r+=list(np.array(D).T.ravel()); b=s.b; mb=m[b['gm']].astype(float); ng=m.sum(); rb=np.isfinite(b['la']); r+=[(mb*(b['ev']>=95)*(b['la']>=lo)*(b['la']<hi_)).sum()/ng for lo,hi_ in HC]+[100*(mb*(b['la']>=lo)*(b['la']<hi_)).sum()/(mb*rb).sum() for lo,hi_ in SC]
        a=s.a; ma=m[a['gm']].astype(float); z=np.zeros(len(ma),int); w=s.hold['F'].w(a['cell'],z,ma); i=ma>0; g=s.agrp[i]; d=a['d'][i]; mi=ma[i]; n=np.bincount(g,mi); mu=np.bincount(g,mi*d)/np.maximum(n,1e-9); e=(d-mu[g])*np.sqrt(n/np.maximum(n-1,1))[g]; x=np.where(n[g]>1.5,w[i],0); o=np.argsort(e); r+=[np.sqrt((x*e*e).sum()/x.sum())]+wq(e[o],x[o],(10,50,90))
        dd=(a['dep']>=12)&(a['dep']<=48); nod=a['cell']%36+36*a['kind']
        for k in (dd,dd&(a['cell']%3==s.inside),dd&(a['kind']==0)&(a['mph']>=93)): p=fe(a['dep'][k],a['d'][k],nod[k],ma[k]); r.append(p[0]/p[1])
        p=fe(a['ad'],a['d'],nod,ma); r+=[p[0]/np.sqrt(p[1]*p[2]),10*p[0]/p[1]]; return np.array(r,float)
    inside=2   # ins is made + on the hitter's side (checked in rows757.py)
    def groups(s):   # the group a ball's own cell reads, for the means inside cells
        lv=s.hold['all'].lev; l=lv[s.t['s'],s.t['cell']]; s.grp=pd.factorize((l*2000+LV[l,s.t['cell']])*9+s.t['s'])[0]; lf=s.hold['F'].lev[0]; l=lf[s.a['cell']]; s.agrp=pd.factorize(l*2000+LV[l,s.a['cell']])[0]; return s
def build(M):   # M: MLB with d, cell, step. The holds, from MLB's counts alone
    t=M[touched(M,9)]; sel=lambda t:[(t.y==y).values for y in YS]+[((t.y<2026)&(t.odd==0)).values]; c,s=t.cell.values,t.s.values; h={}
    f=lambda c,s,S,n:Hold(borrow(c,[(c[i],s[i]) for i in S],5,n),np.bincount(c,minlength=NC)/len(c)); h['all']=f(c,s,sel(t),9)
    for k in range(3): x=t[t.kind==k]; h[k]=f(x.cell.values,x.s.values,sel(x),9)
    a=M[touched(M,999)]; h['F']=f(a.cell.values,np.zeros(len(a),int),sel(a),1); return h
