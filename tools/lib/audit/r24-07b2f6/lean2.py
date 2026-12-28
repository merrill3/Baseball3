# 7b2f6h (594), 1: is the tie between the charged man's start and this ball's line in the pitch, or is the start written after contact? MLB's plays (low balls), beside P0 with starts by the rule (they know batter and hand, not pitch, not ball: what charging alone makes; by direction, to the nearest).   python3 -W ignore lean2.py [YEARS=2026]
import sys; Y0=[a for a in sys.argv[1:] if '=' in a]; sys.argv=['x','P0-F']+Y0
from sec import *; import men
q=pd.read_pickle('/root/w/q.pkl').drop_duplicates('ab').set_index('ab'); bb=pd.read_pickle('/root/w/b.pkl').drop_duplicates('ab').set_index('ab'); c=pd.read_pickle('/root/w/ctx.pkl').drop_duplicates('ab').set_index('ab'); S=men.spray(YR)
KIND={'FF':'F','SI':'I','FC':'C','SL':'B','ST':'B','SV':'B','CU':'B','KC':'B','CH':'O','FS':'O'}
def frame(d,mlb):
    d=d.copy(); d['ab']=d.game_pk*1000+d.at_bat_number if mlb else d.ab; d=d[d.ab.isin(q.index)&d.ab.isin(bb.index)&d.pos.isin([4,5,6])].copy()
    if not mlb: r=np.random.default_rng(5); X,Y=GX(d.sx_)+r.uniform(-7.5,7.5,len(d)),GY(d.sy_)+r.uniform(-7.5,7.5,len(d)); d['ds']=np.degrees(np.arctan2(X,Y)); d['deep']=np.hypot(X,Y)
    g=q.loc[d.ab]; b=bb.loc[d.ab]; d['g']=g.q.values; d['ev']=g.ev.values; d['la']=g.la.values; d['R']=g.R.values.astype(bool); d['px']=np.where(d.R,b.plate_x,-b.plate_x); d['px']=d.px.clip(-1.6,1.6); d['pz']=b.plate_z.clip(.8,4.2).values; d['sp']=(b.release_speed.values-88)/5; d['kind']=b.pitch_type.map(KIND).fillna('F').values; d['ph']=(d.ab.map(c.p_throws)=='R')*1.; d['st']=d.ab.map(c.strikes).clip(0,2); d['balls']=d.ab.map(c.balls); d['bs']=g.b.values.astype(int); d['o']=b.outs_when_up.values; d['game']=g.game_pk.values; d['bat']=g.batter.values
    d['pu']=men.pull(pd.Series(d.ab.values),pd.Series(d.bat.values),pd.Series(g.y.values),pd.Series(d.R.values),pd.Series(d.game.values),S)[0]; d=d[d.ds.between(-50,50)&d.px.notna()&d.pz.notna()&np.isfinite(d.pu)&np.isfinite(d.sp)].copy(); d['who_']=d.id.values if mlb else 0; d['thru']=d.thru.astype(bool); return d
def rule(x): st=pd.get_dummies(x.bs.astype(int).astype(str)+'/'+x.o.astype(int).astype(str)).astype(float).iloc[:,1:]; k=pd.get_dummies(x.st.astype(int)).astype(float).iloc[:,1:]; return np.c_[np.ones(len(x)),x.pu,x.ph,k.values,st.values]
def pitch(x,which='shks'):
    K=pd.get_dummies(x.kind).astype(float).reindex(columns=list('ICBO'),fill_value=0.).values; L=[]
    if 's' in which: L+=[np.c_[x.px,x.px**2,x.px*x.ph]]
    if 'h' in which: L+=[np.c_[x.pz-2.3,(x.pz-2.3)**2]]
    if 'k' in which: L+=[K,K*x.ph.values[:,None]]
    if 'v' in which: L+=[np.c_[x.sp,x.sp**2]]
    if which=='shkv': L+=[K*x.px.values[:,None],K*(x.pz.values[:,None]-2.3),(x.px*(x.pz-2.3)).values[:,None]]
    return np.concatenate(L,1)
def fit(X,y,w): return np.linalg.lstsq(X*np.sqrt(w)[:,None],y*np.sqrt(w),rcond=None)[0]
def tie(x,P=None):   # slope of the ball's line on his start, the rest held; error robust
    a=x.ds.clip(*np.percentile(x.ds,[1,99])).values; X=rule(x) if P is None else np.c_[rule(x),P]; w=np.maximum(x.w.values,1e-6); r=a-X@fit(X,a,w); y=x.g.values; e=y-X@fit(X,y,w); b=np.sum(w*r*e)/np.sum(w*r*r); return b,np.sum((w*r*(e-b*r))**2)**.5/np.sum(w*r*r)
M=frame(mlbplays(YR),True); M=M[M.w>0]; O={n:frame(oursown('P0-F',near=t),False) for n,t in (('ours by direction',False),('ours nearest',True))}; L=[('MLB',M)]+list(O.items())
if __name__=='__main__':
    print(YR,{n:len(d) for n,d in L}); hard=lambda d:d[d.ev>=85]; G=[(p,R) for p in (5,6,4) for R in (True,False)]; hd='  '.join('%s v %s'%(PN[p],'LR'[R]) for p,R in G)
    print('1. THE TIE, 85 up, degrees of ball a degree of start, more and more held:',hd)
    for n,d in L:
        for t,wh in (('rule',None),('+ side','s'),('+ height','h'),('+ kind','k'),('+ speed','v'),('+ all, crossed','shkv')): print('  %-18s %-15s %s'%(n,t,' | '.join('%+.2f (%.2f)'%tie(x,None if wh is None else pitch(x,wh)) for x in (hard(d)[(hard(d).pos==p)&(hard(d).R==R)] for p,R in G))))
    print('2. WHERE HE STANDS by the pitch, rule held, all low balls: degrees toward right field (error); depth ft')
    ck=(('a foot farther outside',lambda x:x.px.values),('a foot higher',lambda x:x.pz.values),('5 mph faster',lambda x:x.sp.values),('breaking less fastball',lambda x:(x.kind=='B').values*1.),('offspeed less fastball',lambda x:(x.kind=='O').values*1.))
    for n,d in L:
        r=[]
        for p,R in G:
            x=d[(d.pos==p)&(d.R==R)]; w=np.maximum(x.w.values,1e-6); X=np.c_[rule(x),np.array([f(x) for _,f in ck]).T]; k=X.shape[1]-5; o=[]
            for c_ in ('ds','deep'):
                y=x[c_].values; b=fit(X,y,w); e=y-X@b; I=np.linalg.pinv((X*w[:,None]).T@X); V=I@((X*(w*e)[:,None]).T@(X*(w*e)[:,None]))@I; o.append((b[k:],np.sqrt(np.diag(V))[k:]))
            r.append(o)
        for i,(t,_) in enumerate(ck): print('  %-18s %-24s angle %s || depth %s'%(n,t,' | '.join('%+.2f (%.2f)'%(o[0][0][i],o[0][1][i]) for o in r),' | '.join('%+.1f (%.1f)'%(o[1][0][i],o[1][1][i]) for o in r)))
    print('3. WHAT HE CAN\'T KNOW before contact: his depth and the exit speed, rule and pitch held; ft less than at 95-103 mph (error)'); E_=(20,60,70,80,88,95,103,125)
    for n,d in L:
        for p in (5,6,4):
            x=d[d.pos==p]; w=np.maximum(x.w.values,1e-6); X=np.c_[rule(x),pitch(x,'shkv'),x.R*1.,(x.R*x.pu)]; bn=pd.cut(x.ev,E_,labels=False,right=False).values; D=np.array([(bn==k)*1. for k in range(7) if k!=5]).T; Z=np.c_[X,D]; y=x.deep.values; b=fit(Z,y,w); e=y-Z@b; I=np.linalg.pinv((Z*w[:,None]).T@Z); V=np.sqrt(np.diag(I@((Z*(w*e)[:,None]).T@(Z*(w*e)[:,None]))@I)); print('  %-18s %s from %s: %s'%(n,PN[p],E_[:-1],' '.join('%+.1f (%.1f)'%z for z in list(zip(b[-6:],V[-6:]))[:5]+[(0.,0.)]+list(zip(b[-6:],V[-6:]))[5:])))
    print('4. THE TIE by exit speed (rule held), short and second together, third'); 
    for n,d in L: print('  %-18s %s || third %s'%(n,*[' | '.join('%d-%d %+.2f (%.2f)'%(a,b,*(lambda T:(np.average([t[0] for t in T],weights=[1/t[1]**2 for t in T]),sum(1/t[1]**2 for t in T)**-.5))([tie(d[(d.pos==p)&(d.R==R)&(d.ev>=a)&(d.ev<b)]) for p in P for R in (True,False)])) for a,b in ((40,70),(70,80),(80,88),(88,95),(95,102),(102,125))) for P in ((6,4),(5,))]))
    pool=lambda d,P,k:(lambda T:(np.average([t[0] for t in T],weights=[1/t[1]**2 for t in T]),sum(1/t[1]**2 for t in T)**-.5))([tie(z) for z in (d[(d.pos==p)&(d.R==R)&k(d)] for p in P for R in (True,False)) if len(z)>150])
    print('5. THE TIE, 85 up, reads: stopped, through; count none, one, two strikes; ahead (3-0 3-1 2-0) ; nobody on, first only, a man on second')
    for n,d in L: print('  %-18s %s'%(n,' || '.join(('SS 2B ' if P==(6,4) else '3B ')+' | '.join('%s %+.2f (%.2f)'%(t,*pool(d,P,k)) for t,k in (('stopped',lambda d:(d.ev>=85)&~d.thru),('through',lambda d:(d.ev>=85)&d.thru),('0 str',lambda d:(d.ev>=85)&(d.st==0)),('1',lambda d:(d.ev>=85)&(d.st==1)),('2',lambda d:(d.ev>=85)&(d.st==2)),('empty',lambda d:(d.ev>=85)&(d.bs==0)),('first',lambda d:(d.ev>=85)&(d.bs==1)),('second on',lambda d:(d.ev>=85)&((d.bs&2)>0)))) for P in ((6,4),(5,)))))
