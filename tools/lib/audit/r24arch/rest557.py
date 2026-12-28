# Outside question 5, tested (the outfield's rest). Is the doubles' turned sign a runner who waits on a ball in the air?
# Savant's Extra Bases Taken plays (2024 to 2026) joined to Statcast by day and the runner's id. A runner with two out goes on contact; with fewer he waits on a fly.
# So a waiting runner shows as: fewer tries than the estimate on balls in the air with under two out, and not with two out. The batter never waits: his try for third is the control.
import pandas as pd,numpy as np,glob
E=pd.read_pickle('/root/w/brall.pkl')
inv=lambda r,res:np.select([res=='Safe',res=='Hold',res=='Out'],[1-r/.25,-r/.25,(-r-.75)/.25])
E['pp']=((inv(E.rr,E.res)+inv(-E.fr,E.res))/2).clip(.002,.998); E['tr']=(E.res!='Hold')*1.; E['safe']=(E.res=='Safe')*1.; E['outm']=(E.res=='Out')*1.
P=pd.concat([pd.read_csv(f,sep='\t',usecols=['game_pk','game_date','at_bat_number','batter','outs_when_up','on_1b','events','launch_speed','launch_angle','hc_x','hc_y','hit_distance_sc']) for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*.tsv.gz'))])
P=P[P.events.isin(['single','double','triple'])].drop_duplicates(['game_pk','at_bat_number'],keep='last').copy()
for c in ('hc_x','hc_y','launch_angle','launch_speed','on_1b'): P[c]=pd.to_numeric(P[c],errors='coerce')
P['spray']=np.degrees(np.arctan2(P.hc_x-125.42,198.27-P.hc_y)); P['far']=np.hypot(P.hc_x-125.42,198.27-P.hc_y)*2.5
def join(sit,key,ev):
    e=E[E.sit.str.startswith(sit)].copy(); e['two']=e.sit.str.contains('=2'); p=P[P.events.isin(ev)].dropna(subset=[key]).copy(); p[key]=p[key].astype(int)
    p=p.drop_duplicates(['game_date',key],keep=False); e=e.drop_duplicates(['game_date','batter','sit'],keep=False)
    j=e.merge(p,left_on=['game_date','batter'],right_on=['game_date',key],suffixes=('','_p')); return j
def row(d): return '%5d plays | estimate %4.1f | tried %+5.1f | safe %+5.1f | outs of 100 tries %4.1f'%(len(d),100*d.pp.mean(),100*(d.tr-d.pp).mean(),100*(d.safe-d.pp).mean(),100*d.outm.sum()/max(d.tr.sum(),1)) if len(d)>=40 else '%5d plays'%len(d)
LA=((-90,10,'under 10'),(10,18,'10 to 18'),(18,25,'18 to 25'),(25,32,'25 to 32'),(32,90,'32 up'))
for name,sit,key,ev in (('first to home on a double','Runner 1B, Hold 3B / Go HP','on_1b',['double']),('first to third on a single','Runner 1B, Hold 2B / Go 3B','on_1b',['single']),('the batter, second to third (he never waits)','Batter 2B, Going for 3B','batter',['double','triple']),('the batter, first to second','Batter 1B, Going for 2B','batter',['single','double'])):
    j=join(sit,key,ev); print('\n%s: joined %d of %d'%(name,len(j),E.sit.str.startswith(sit).sum()))
    for two in ((False,True) if 'Runner' in sit else (None,)):
        d=j if two is None else j[j.two==two]; print('  %s: all %s'%('every out' if two is None else ('two out' if two else 'under two out'),row(d)))
        for a,b,n in LA: print('     launch %-9s %s'%(n,row(d[(d.launch_angle>=a)&(d.launch_angle<b)])))
        for a,b in ((0,250),(250,300),(300,340),(340,500)): print('     landed/picked up %3d to %3d ft  %s'%(a,b,row(d[(d.far>=a)&(d.far<b)])))
    if 'Runner' in sit:
        # the waiting runner, in one number: logit of trying against the estimate's logit, with "in the air" (launch 18 up) by outs
        d=j[j.pp.between(.03,.97)&j.launch_angle.notna()].copy(); lg=np.log(d.pp/(1-d.pp)); air=(d.launch_angle>=18)*1.; two=d.two*1.
        X=np.c_[np.ones(len(d)),lg,two,air*(1-two),air*two]; y=d.tr.values; b=np.zeros(5)
        for _ in range(50):
            p=1/(1+np.exp(-X@b)); H=(X*(p*(1-p))[:,None]).T@X; b=b+np.linalg.solve(H,X.T@(y-p))
        se=np.sqrt(np.diag(np.linalg.inv(H))); print('  fit (logit of trying; %d plays): in the air with under two out %+.2f (%.2f); in the air with two out %+.2f (%.2f)'%(len(d),b[3],se[3],b[4],se[4]))
