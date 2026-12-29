# 7b2o part 3 and 4: MLB's kinds and ours side by side, a league-season of 2,430 games each, price in runs a play on MLB's run table, "against" the same bases and outs without the kind. python3 -I -W ignore beside.py > out/beside.txt   (after extract.py, retro.py, ours.py)
import pandas as pd,numpy as np,importlib.util as iu,os
H=os.path.dirname(os.path.abspath(__file__))
def mod(n):
    s=iu.spec_from_file_location(n,H+'/'+n+'.py'); m=iu.module_from_spec(s); s.loader.exec_module(m); return m
KD,RK=mod('kinds'),mod('retro_kinds')
def ex(R,n): return pd.Series([any(q[0]==n for q in e) if e else False for e in R.ex],index=R.index)
def ourkinds(R):
    K={}; hit=R.code.isin(['1B','2B','3B','HR']); E=R.code=='E'; fd=R.fd; of=fd.isin(['LF','CF','RF']); thr=ex(R,'throw'); fld=ex(R,'field')
    rn=[r if r else [None]*3 for r in R.rn]; out=pd.Series([any(v==0 for v in r) for r in rn],index=R.index); adv=R.err.notna(); tag=R.tag.map(lambda t:t['ok'] if isinstance(t,dict) else -1)
    K['error: batter reaches, a grounder misplayed']=E&fld&~thr&~of; K['error: batter reaches, a ball in the air dropped']=E&~fld; K['error: batter reaches, thrown']=E&thr
    K['error on a hit, an extra base']=adv&hit; K['error on an out']=adv&~hit; inthr=pd.Series([any(q[0]=='throw' and q[1] in ('P','C','1B','2B','3B','SS') and (q[2] or 0)>=2 for q in e) if e else False for e in R.ex],index=R.index)
    K["fielder's choice, nobody out, no error"]=(R.code=='1B')&inthr&~out; K["fielder's choice, nobody out, with an error"]=E&inthr
    K['runner out on a hit']=hit&out; K['batter out trying for more on his hit']=hit&(R.bt==0)
    K['runner doubled off after a catch']=(R.c==1)&out; K['runner out advancing after a catch']=tag==0
    f=[]
    for r,o,c in zip(rn,R.occ,R.code):
        z=False
        if c=='FC':
            for i,v in enumerate(r):
                if v==0 and not all(o>>j&1 for j in range(i)): z=True
        f.append(z)
    K['runner out at the next base, not forced']=pd.Series(f,index=R.index)
    K['ground double play not through second']=(R.code=='DP')&pd.Series([r[0]!=0 for r in rn],index=R.index)
    K['deflected, a hit']=R.kn==1; K['batter takes second on the throw']=(R.code=='1B')&(R.bt==2)&~adv
    K['catcher interference']=R.res=='CI'; K['strike three gets away, batter on first']=R.k3==1; K['inside-the-park home run']=(R.code=='HR')&~ex(R,'hr')
    K['triple play']=(R.outs2-R.outs==3)&R.x.notna()
    K['double play by one fielder']=(R.outs2-R.outs>=2)&(R.c==1)&pd.Series([sum(q[0]=='out' for q in e)==1 and all(q[4]==f for q in e if q[0]=='out') if e else False for e,f in zip(R.ex,R.fd)],index=R.index)
    B={}; b=R.e
    B['steal of second']=(b=='sb')&(R['from']==1); B['steal of third']=(b=='sb')&(R['from']==2); B['caught stealing second']=(b=='cs')&(R['from']==1); B['caught stealing third']=(b=='cs')&(R['from']==2)
    B['pickoff throw gets away']=b=='poe'; B['steal, then more on a bad throw']=b=='sbe'; B['wild pitch']=b=='wp'; B['passed ball']=b=='pb'; B['balk']=b=='bk'; B['foul fly dropped']=b=='fe'
    B['steal of home']=(b=='sb')&(R['from']==3)
    n=R.shift(-1); pr=R.shift(1); B['two or more steal at once']=(b=='sb')&(R['from']==2)&(n.e=='sb')&(n['from']==1)|(b=='cs')&(n.e=='adv')
    K['strikeout and a runner out']=(R.res=='K')&(R.k3!=1)&(n.e=='cs')&(R.s==n.s)&(R.i==n.i)&(R.h==n.h)
    K['no batter finished (inning ended on the bases)']=(b=='cs')&(R.outs2==3)&~((pr.res=='K')&(pr.k3!=1)&(pr.i==R.i))
    K['steal, wild pitch or out on the bases with the last pitch']=R.res.isin(['K','BB'])&n.e.isin(['sb','cs'])&(R.i==n.i)&(R.h==n.h)&(R.s==n.s)&False
    B['error, any']=E|adv|b.isin(['poe','sbe','fe'])|(R.res=='CI')
    return pd.DataFrame(K),pd.DataFrame(B)
def ourprice(R,m,pool):
    a=R[m&R.w.notna()]
    if pool is None or not len(a): return a.w.mean(),np.nan
    p=R[pool&~m&R.w.notna()].groupby(['occ','outs']).w.mean(); return a.w.mean(),np.nanmean(a.w-p.reindex(pd.MultiIndex.from_arrays([a.occ,a.outs])).values)
if __name__=='__main__':
    x=pd.read_pickle('/root/w/x.pkl'); K=KD.kinds(x); e=x.events.fillna(''); G=x.game_pk.nunique(); outb,hit,airo,so=KD.pools(x,K); y=sorted(x.y.unique()); GY=x.groupby('y').game_pk.nunique()
    T=RK.load(); Q=RK.kinds(T); GT=T.gid.nunique(); TY=T.groupby('y').gid.nunique(); T['w1']=T.w.where(T.bend<0)
    R=pd.read_pickle('/root/w/o.pkl'); O,B=ourkinds(R); GO=(R.e=='end').sum(); S=sorted(R.s.unique()); gs=R[R.e=='end'].groupby('s').size()
    ob=R.code.isin(['GO','FO','LO','PO','DP','FC']); oa=(R.c==1); ok=(R.res=='K'); f=2430/GO
    print('a league-season is 2,430 games. MLB: words %d games, codes %d; ours %d games'%(G,GT,GO)); print('%-58s'%'kind','MLB by year          MLB    ours (sd of seasons)  | MLB against, runs | ours against, runs')
    def line(k,yr,m,mr,o,os,orr): print('%-58s'%k,' '.join('%5.0f'%v for v in yr),'%7.0f'%m,'%7.0f (%4.0f)'%(o,os),'  | %6.2f %6.0f | %6.2f %6.0f'%(mr,mr*m,orr if orr==orr else 0,(orr if orr==orr else 0)*o))
    FAM={'batter reaches':(outb,ob),'after a catch':(airo,oa),'strike three gets':(so,ok),'strikeout and a':(so,ok),'ground-rule':(e.eq('double'),R.code=='2B'),'infield fly':(airo,oa)}
    same={'error on a hit, an extra base','batter out trying for more on his hit','runner out on a hit','batter takes second on the throw'}
    for k in K:
        m=K[k]; o=O[k] if k in O else pd.Series(False,index=R.index)
        if k in same:
            z=[];zo=[]
            for h,c in (('single','1B'),('double','2B'),('triple','3B')):
                q=e.eq(h); n=(m&q&x.w.notna()).sum(); 
                if n: z.append((KD.price(x[q],m[q],q[q])[1],n))
                q=R.code==c; n=(o&q&R.w.notna()).sum()
                if n: zo.append((ourprice(R[q],o[q],q[q])[1],n))
            mr=sum(a*b for a,b in z)/sum(b for a,b in z); orr=sum(a*b for a,b in zo)/sum(b for a,b in zo) if zo else np.nan
        else:
            p=next((v for a,v in FAM.items() if a in k),(None,None)); a=KD.price(x,m,p[0]); mr=a[1] if a[1]==a[1] else a[0]; a=ourprice(R,o,p[1]); orr=a[1] if a[1]==a[1] else a[0]
        line(k,[m[x.y==v].sum()*2430/GY[v] for v in y],m.sum()*2430/G,mr,o.sum()*f,np.std([o[R.s==s].sum()*2430/gs[s] for s in S],ddof=1),orr)
    print('--- between pitches (codes); the price is of those that end no plate appearance')
    for k in Q:
        m=Q[k]; o=B[k] if k in B else pd.Series(False,index=R.index)
        line(k,[m[T.y==v].sum()*2430/TY[v] for v in (2024,2025,2026)],m.sum()*2430/GT,T.w1[m].mean() if T.w1[m].notna().any() else T.w[m].mean(),o.sum()*f,np.std([o[R.s==s].sum()*2430/gs[s] for s in S],ddof=1),R.w[o].mean())
