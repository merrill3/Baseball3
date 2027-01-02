# 7b2g14 (758): shared: the loader (757's reader, games numbered by sorted id), full cells, the hitters' thirds, every row. Counts and fitted numbers only. python3 -I -B -W ignore
import sys,os,glob,numpy as np,pandas as pd; from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2g13'); import lib757 as L7
L5=L7.L5; W=L7.W; YS=(2024,2025,2026); EY=(2021,2022,2023); ST=np.arange(-6,7,2); KN=L7.KN; NC=1512; PQ=(25,50,75,90); LC4=L7.LC4; HC=L7.HC; SC=L7.SC; GS='ABCDEF'; LIM=7; NB=1400
keep=lambda r:r[0] not in 'ABD' or r[2].split()[-1] not in ('-8','+8')
NM=[r for r in L7.names() if keep(r)]; G=np.array([r[0] for r in NM]); NR=len(NM); assert NR==113 and [(G==g).sum() for g in GS]==[32,14,17,28,13,9]
IA=[np.arange(0,7),np.arange(7,14)]; IK=[np.arange(14,23),np.arange(23,32)]; IB=[np.arange(32,39),np.arange(39,46)]; ICS=46; IC=np.arange(47,63); ID=np.arange(63,91); IE=[np.arange(91,95),np.arange(95,104)]; IF=np.arange(104,113)
SETS=('all','2024','2025','2026','even','odd','input','judged')
def sets(y,o): I=(y<2026)&(o==0); return dict(zip(SETS,(y>0,y==2024,y==2025,y==2026,o==0,o==1,I,~I)))
def theirs():   # 757's reader; its own game number is file order, so the ids are read again for a number by sorted id
    p=W+'/m758.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    f=pd.factorize; L7.pd.factorize=lambda a,**k:f(a,sort=True) if getattr(a,'name','')=='game_pk' else f(a,**k)
    try: m=L7.theirs() if not os.path.exists(W+'/m757.pkl') else None
    finally: L7.pd.factorize=f
    assert m is not None,'remove m757.pkl first: it holds games by file order'
    os.rename(W+'/m757.pkl',p); return m
def early():   # fouls and balls in play of 2021 to 2023: only what C's speeds, E and the level need
    p=W+'/e758.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    L=[]
    with Pool(4) as P:
        for j,k in ((2,'bip'),(1,'foul')): d=pd.concat(P.map(L7._rd,sorted(glob.glob(W+'/early/%s/%s-*.csv'%(k,k)))),ignore_index=True).drop_duplicates(L5.K3); L.append((d[~d.bunt] if j==2 else d[d.description=='foul']).assign(res=j))
    d=pd.concat(L,ignore_index=True).drop_duplicates(L5.K3); d=d[d.home_team!='COL'].reset_index(drop=True)
    m=pd.DataFrame(dict(y=d.game_year.astype(int),gm=pd.factorize(d.game_pk,sort=True)[0],la=d.launch_angle,ev=d.launch_speed,res=d.res)); m.to_pickle(p); return m
own=L7.own; fe=L7.fe; wq=L7.wq
def touched(q,lim): return ((q.res>0)&q.dep.notna()&q.ad.notna()&(q.d.abs()<=lim)).values
def setup(q,cut):
    z=np.digitize(q.z.values,cut[0]); x=np.digitize(q.ins.values,cut[1]); dp=np.digitize(q.dep.values,np.arange(12,49,3)); q['cell']=((q.kind.values*14+dp)*2+(q.st.values>=2))*18+z*3+x; q['s']=np.clip(np.round(q.d.fillna(0).values/2),-3,3).astype(int)+3; return q
def spread(q):   # a hitter's (side, season) own SD of d over all swings with a d
    u=pd.factorize(q.unit*10000+q.y)[0]; ok=q.d.notna().values; n=np.bincount(u,ok); s=np.sqrt(np.bincount(u,np.where(ok,q.d.fillna(0)**2,0))/np.maximum(n,1)); return u,s
def prepare(M):   # MLB's cuts, full cells, mix, thirds: fixed for everyone
    t=M[touched(M,LIM)]; cut=(np.percentile(t.z.values,[100/6*i for i in range(1,6)]),np.percentile(t.ins.values,[100/3,200/3])); M=setup(M,cut); u,s=spread(M); i=touched(M,LIM); v=np.sort(s[u][i]); tc=v[[len(v)//3,2*len(v)//3]]
    t=M[i]; full=np.ones(NC,bool); ff=np.ones(NC,bool); a=M[touched(M,999)]
    for y in YS:
        k=(t.y==y).values; full&=np.bincount(t.cell.values[k]*7+t.s.values[k],minlength=NC*7).reshape(NC,7).min(1)>=5; ff&=np.bincount(a.cell.values[(a.y==y).values],minlength=NC)>=5
    mix=np.bincount(t.cell.values,minlength=NC).astype(float); mf=np.bincount(a.cell.values,minlength=NC).astype(float); return dict(cut=cut,tc=tc,mix=mix*full,allmix=mix,mf=mf*ff,allmf=mf)
def evq(ev,key,w,nk,ps):   # quantiles of a speed on the .1 grid, a ball spread over its grid step
    b=np.clip(np.round(ev*10).astype(int),0,NB-1); c=np.cumsum(np.bincount(key*NB+b,w,nk*NB).reshape(nk,NB),1); T=c[:,-1]; out=[]
    for p in ps:
        g=p/100*T; j=(c<g[:,None]).sum(1); lo=np.where(j>0,c[np.arange(nk),np.maximum(j-1,0)],0); h=c[np.arange(nk),np.minimum(j,NB-1)]-lo; out.append((j-.5+(g-lo)/np.maximum(h,1e-12))/10)
    return np.array(out)
def esix(e_ev,e_la,res,gm,m,ng):   # C's 16 foul speeds, E's 13, the level: as played. m: each game's count
    mm=m[gm].astype(float); rd=np.isfinite(e_ev)&np.isfinite(e_la); r=[]; f=(res==1)&rd; k=np.digitize(e_la,[-20,25,50]); r+=list(evq(e_ev[f],k[f],mm[f],4,PQ).T.ravel())
    b=res==2; rb=b&np.isfinite(e_la); r+=[(mm*(b&(e_ev>=95)&(e_la>=lo)&(e_la<hi))).sum()/ng for lo,hi in HC]+[100*(mm*(b&(e_la>=lo)&(e_la<hi))).sum()/(mm*rb).sum() for lo,hi in SC]
    i=rd&(res>0); r.append(evq(e_ev[i],np.zeros(i.sum(),int),mm[i],1,PQ).mean()); return r
class Side:   # one sample laid out once; rows(m) for any count a game: 113 rows and the level of exit speed
    def __init__(s,q,A):
        s.A=A; s.ng=int(q.gm.max())+1; f=q.groupby('gm'); s.gy=f.y.first().reindex(range(s.ng)).values; s.go=f.odd.first().reindex(range(s.ng)).values
        u,sd=spread(q); q=q.assign(th=np.digitize(sd[u],A['tc'])); ar=lambda t,cs:{c:t[c].values for c in cs.split()}
        t=q[touched(q,LIM)]; t=t[A['mix'][t.cell.values]>0]; t=t.assign(u=t.la-t.aa); s.t=ar(t,'gm cell s kind res la ev u th z ins dep st'); t=s.t; s.un=(t['res']==1)&(np.isnan(t['la'])|np.isnan(t['ev'])); s.ts=t['th']*7+t['s']
        s.key=t['cell']*21+s.ts; h=q[q.res>0]; s.h=ar(h,'gm la ev res'); f=q[q.res==1]; s.f=ar(f,'gm la ev bs mph'); a=q[touched(q,999)]; a=a[A['mf'][a.cell.values]>0]; s.a=ar(a,'gm cell d ad dep kind mph')
        k=np.isfinite(t['u']); s.ku=np.flatnonzero(k); s.gu=pd.factorize(t['cell'][k]*7+t['s'][k])[0]; s.ga=pd.factorize(s.a['cell'])[0]
    def w(s,mm,kind=None):   # a ball's weight: its cell's mix over the cell's count at this step in this third; each third x step sums to 1
        n=np.bincount(s.key,mm,NC*21); x=s.A['mix'][s.t['cell']]*mm/np.maximum(n[s.key],1e-9)
        if kind is not None: x=x*(s.t['kind']==kind)
        return x/np.maximum(np.bincount(s.ts,x,21),1e-12)[s.ts]
    def kept(s,mm): n=np.bincount(s.key,mm,NC*21).reshape(NC,21)>0; return (s.A['mix'][:,None]*n).sum(0)/s.A['mix'].sum()
    def rows(s,m,way=1):
        t=s.t; mm=m[t['gm']].astype(float); ts=s.ts; un=s.un; rf=(t['res']==1)&~un; av=lambda a:a.reshape(3,7).mean(0); bc=lambda x:np.bincount(ts,x,21); fair=t['res']==2; fh=rf&(t['la']>=25)
        def fix(w,key,n): a=np.bincount(key,w*un,n); b=np.bincount(key,w*rf,n); return np.where(un,0,w*np.where(rf,1+(a/np.maximum(b,1e-12))[key],1))
        kk=ts*3+t['kind']; w=s.w(mm); w2=fix(w,kk,63) if way==2 else w; r=list(100*av(bc(w*fair)))+list(100*av(bc(w2*fh))); fa,hi=[],[]
        for k in range(3): x=s.w(mm,k); x2=fix(x,kk,63) if way==2 else x; fa+=list(100*av(bc(x*fair))[[1,3,5]]); hi+=list(100*av(bc(x2*fh))[[1,3,5]])
        r+=fa+hi; i=s.ku[mm[s.ku]>0]; g=s.gu[mm[s.ku]>0]; u=t['u'][i]; mi=mm[i]; n=np.bincount(g,mi); e=(u-(np.bincount(g,mi*u)/np.maximum(n,1e-9))[g])*np.sqrt(n/np.maximum(n-1,1))[g]; x=np.where(n[g]>1.5,w2[i],0); si=ts[i]
        r+=list(av(np.sqrt(np.bincount(si,x*e*e,21)/np.bincount(si,x,21)))); o=np.lexsort((e,si)); cut=np.searchsorted(si[o],np.arange(22)); v=[]
        for j in range(21): k=o[cut[j]:cut[j+1]]; a=wq(e[k],x[k],(25,75)); v.append(a[1]-a[0])
        r+=list(av(np.array(v))); ng=m.sum(); f=s.f; mf=m[f['gm']].astype(float); rd=np.isfinite(f['ev'])&np.isfinite(f['la']); tr=np.isfinite(f['bs'])&(f['bs']>=50); sq=rd&tr&(f['ev']>=.8*(1.23*np.nan_to_num(f['bs'])+.2116*f['mph'])); r.append(100*(mf*sq).sum()/(mf*(tr&(rd|(way==2)))).sum())
        h=s.h; x6=esix(h['ev'],h['la'],h['res'],h['gm'],m,ng); r+=x6[:16]; ok=np.isfinite(t['ev'])&np.isfinite(t['la']); D=evq(t['ev'][ok],ts[ok],w2[ok],21,PQ); r+=list(D.reshape(4,3,7).mean(1).ravel()); r+=x6[16:29]
        a=s.a; ma=m[a['gm']].astype(float); i=ma>0; n0=np.bincount(a['cell'],ma,NC); x=(s.A['mf'][a['cell']]*ma/np.maximum(n0[a['cell']],1e-9))[i]; g=s.ga[i]; d=a['d'][i]; mi=ma[i]; n=np.bincount(g,mi); e=(d-(np.bincount(g,mi*d)/np.maximum(n,1e-9))[g])*np.sqrt(n/np.maximum(n-1,1))[g]; x=np.where(n[g]>1.5,x,0); o=np.argsort(e); r+=[np.sqrt((x*e*e).sum()/x.sum())]+wq(e[o],x[o],(10,50,90))
        dd=(a['dep']>=12)&(a['dep']<=48); nod=a['cell']%36+36*a['kind']
        for k in (dd,dd&(a['cell']%3==2),dd&(a['kind']==0)&(a['mph']>=93)): p=fe(a['dep'][k],a['d'][k],nod[k],ma[k]); r.append(p[0]/p[1])
        p=fe(a['ad'],a['d'],nod,ma); r+=[p[0]/np.sqrt(p[1]*p[2]),10*p[0]/p[1]]; return np.array(r+[x6[29]],float)
