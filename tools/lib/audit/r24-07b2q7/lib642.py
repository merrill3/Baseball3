# 7b2q7: MLB's man on second alone, under two out, on a ball an infielder had (641's plays), one row a play with his speed; and the shares by slice. Used by the other scripts here.
import sys,os; H0=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H0+'/../r24-07b2q4',H0+'/../r24-07b2q6']; from lib639 import *; import lib639
E=[-45,-30,-22.5,-15,-7.5,0,7.5,15,22.5,30,45]; N10=['line to -30','-30 to -22','-22 to -15','-15 to -8','-8 to 0','0 to 8','8 to 15','15 to 22','22 to 30','30 to line']
WHO=[('pitcher, catcher',(1,2)),('first',(3,)),('second',(4,)),('third',(5,)),('short',(6,))]
def frame(d):
    d=d[(d.outs<2)&(d.st=='2')&(d.d!='error')&(d.r2!='oth')&d.dir.notna()].copy(); d['go']=d.r2.isin(['up','out','over'])*1.; d['sl']=np.clip(np.digitize(d.dir,E)-1,0,9); d['P']=d.pos.isin((1,2)); d['cell']=np.where(d.P,10+np.clip(d.sl,2,8),d.sl); return d.reset_index(drop=True)
def plays():
    d=mlb(); from codes641 import how; d=d.merge(pd.read_pickle('/root/w/code641.pkl')[['game_pk','at_bat_number','ev']].rename(columns={'ev':'cd'}),on=['game_pk','at_bat_number'],how='left'); z=[how(e) if e==e else (None,'') for e in d.cd]; d['by3']=[a for a,_ in z]; d['hands']=[b for _,b in z]; d=frame(d); d['own']=(d.r2=='out')&(d.by3=='fielder')
    V=pd.concat([pd.read_csv('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig').assign(y=y) for y in (2024,2025,2026)]).drop_duplicates(['player_id','y']).set_index(['player_id','y']).sprint_speed; d['v']=V.reindex(pd.MultiIndex.from_arrays([d.on_2b,d.y])).values; d['who2']=d.on_2b; return d
def habit(d): return d.groupby('cell').go.transform('mean')
def pairs(d,e,w='who2'):
    """the variance between runners beyond chance: mean product of two different plays of one runner"""
    g=pd.DataFrame({'w':d[w].values,'e':np.asarray(e)}).groupby('w').e; s,q,n=g.sum(),(g.apply(lambda x:(x**2).sum())),g.size(); return ((s**2-q).sum()/(n*(n-1)).sum()),(s**2-q).values,(n*(n-1)).values
def pairsd(d,e,w='who2',B=2000,seed=1):
    v,a,b=pairs(d,e,w); r=np.random.default_rng(seed); k=r.integers(0,len(a),(B,len(a))); x=a[k].sum(1)/b[k].sum(1); return v,x.std(),np.percentile(x,[5,95])
sd=lambda v:100*np.sign(v)*abs(v)**.5
