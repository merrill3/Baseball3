# 547d part 1: our speed less MLB's by kind, in parts that add up: his own fastball (rest speed, starters and relievers), who throws the pitches, who throws that kind, the drop inside a game, the kind's step under his own fastball.   python3 -W ignore split.py ARM [2026]
import sys,numpy as np,pandas as pd
KD=['four-seam','sinker','cutter','slider','sweeper','curve','change','splitter']; B=[0,5,10,15,25,35,45,60,75,90,999]; NB=['1-5','6-10','11-15','16-25','26-35','36-45','46-60','61-75','76-90','91+']
def drop(d):
    """mph by pitch number in the game, inside one pitcher, game and kind; starters and relievers apart; 0 over pitches 1 to 15"""
    G={}
    for sp in (True,False):
        x=d[(d.sp==sp)&d.k.between(0,7)]; b=np.clip(np.digitize(x.n,[u+1 for u in B[1:-1]]),0,9 if sp else 4); g=x.groupby(['yr','game_pk','pitcher','k']).ngroup().values
        nb=b.max()+1; X=np.zeros((len(x),nb)); X[np.arange(len(x)),b]=1; c=np.bincount(g); w=lambda a:a-(np.bincount(g,a)/c)[g]
        X=np.column_stack([w(X[:,j]) for j in range(nb)]); y=w(x.v.values); q=np.linalg.lstsq(X[:,1:],y,rcond=None)[0]; q=np.r_[0,q]; n=np.bincount(b,minlength=nb); G[sp]=(q-(q[:3]*n[:3]).sum()/n[:3].sum(),n/n.sum())
    return G
def load(w,yrs=None):
    d=pd.read_pickle('/root/w/v/f-%s.pkl'%w); d=d[d.v.notna()&(d.v>=65)]; d=d[d.yr.isin(yrs)] if yrs else d; return d.reset_index(drop=True)
def table(d):
    G=drop(d); x=d[d.k.between(0,7)].copy(); sp=x.sp.values; b=np.clip(np.digitize(x.n,[u+1 for u in B[1:-1]]),0,9); x['g']=np.where(sp,G[True][0][b],G[False][0][np.minimum(b,4)]); x['r']=x.v-x.g; x['id']=x.pitcher.astype('int64')*10000+x.yr
    a=x.groupby(['id','sp','k']).agg(n=('v','size'),r=('r','sum'),g=('g','sum'),v=('v','sum')).reset_index(); f=a[a.k<2].groupby(['id','k'])[['n','r']].sum(); f=(f.r/f.n).unstack(); m=a[a.k<2].groupby(['id','k']).n.sum().unstack().fillna(0); both=(m[0]>=50)&(m[1]>=50); w=np.minimum(m[0],m[1])[both]; gap=((f[0]-f[1])[both]*w).sum()/w.sum()
    # rest speed A by pitcher and role: four-seamers, sinkers lifted by the usual difference
    q=a[a.k<2].copy(); q['r']+=q.n*gap*(q.k==1); A=q.groupby(['id','sp'])[['n','r']].sum(); A=(A.r/A.n).rename('A'); A0=q.groupby('id')[['n','r']].sum(); A0=(A0.r/A0.n).rename('A0'); a=a.join(A,on=['id','sp']).join(A0,on='id'); a['A']=a.A.fillna(a.A0); return a[a.A.notna()].reset_index(drop=True),gap,G
def parts(a,w=None):
    n=a.n*(1 if w is None else w); m=lambda x,i:(x[i]*n[i]).sum()/n[i].sum(); al=np.ones(len(a),bool); S=a.sp.values; o={'share':m(1.*S,al),'SP':m(a.A,S),'RP':m(a.A,~S)}
    o['all']=m(a.A,al)
    for k in range(8):
        i=(a.k==k).values; vb,gb=a.v[i]/a.n[i],a.g[i]/a.n[i]; nn=n[i]; W=nn.sum(); o['v%d'%k]=(vb*nn).sum()/W; o['who%d'%k]=m(a.A,i)-o['all']; o['g%d'%k]=(gb*nn).sum()/W; o['st%d'%k]=o['v%d'%k]-m(a.A,i)-o['g%d'%k]
    return pd.Series(o)
def boot(a,B=150,seed=1):
    r=np.random.default_rng(seed); p=np.where(a.id%10000<1000,a.id,a.id//10000); u,ix=np.unique(p,return_inverse=True); o=[]
    for _ in range(B): o.append(parts(a,np.bincount(r.integers(0,len(u),len(u)),minlength=len(u))[ix]))
    return pd.DataFrame(o).std()
if __name__=='__main__':
    ys=(2026,) if '2026' in sys.argv else None; M,O=load('mlb',ys),load(sys.argv[1]); (am,gm,Gm),(ao,go,Go)=table(M),table(O); pm,po=parts(am),parts(ao); em,eo=boot(am),boot(ao); D=po-pm; E=np.hypot(em,eo)
    print('## %s less MLB %s, mph'%(sys.argv[1],ys or '2024-26')); print('four-seam less sinker inside a pitcher: MLB %.2f ours %.2f'%(gm,go)); print("rest speed of the fastball, by pitches: all MLB %.2f ours %.2f (%+.2f, err %.2f) | starters %.2f %.2f (%+.2f, %.2f) | relievers %.2f %.2f (%+.2f, %.2f) | starters' share of pitches %.3f %.3f"%(pm['all'],po['all'],D['all'],E['all'],pm.SP,po.SP,D.SP,E.SP,pm.RP,po.RP,D.RP,E.RP,pm.share,po.share))
    print('  of it: starters slower %+.2f, relievers slower %+.2f, share of pitches %+.2f'%(D.SP*(pm.share+po.share)/2,D.RP*(1-(pm.share+po.share)/2),D.share*((pm.SP+po.SP)/2-(pm.RP+po.RP)/2)))
    print('kind        MLB   ours  whole | own fastball | who throws it | drop in a game | step under his fastball')
    for k in range(8): print('%-10s %.2f %.2f %+.2f (%.2f) | %+.2f (%.2f) | %+.2f (%.2f) | %+.2f (%.2f) | %+.2f (%.2f)   step MLB %.2f ours %.2f; who MLB %+.2f ours %+.2f'%(KD[k],pm['v%d'%k],po['v%d'%k],D['v%d'%k],E['v%d'%k],D['all'],E['all'],D['who%d'%k],E['who%d'%k],D['g%d'%k],E['g%d'%k],D['st%d'%k],E['st%d'%k],pm['st%d'%k],po['st%d'%k],pm['who%d'%k],po['who%d'%k]))
    print('drop inside a game by pitch number, mph (share of pitches of 100)')
    for sp in (True,False):
        for n,G in (('MLB',Gm),('ours',Go)): print('  %-9s %-4s'%('starters' if sp else 'relievers',n),' '.join('%s %+.2f (%.0f)'%(NB[j],G[sp][0][j],100*G[sp][1][j]) for j in range(len(G[sp][0]))))
