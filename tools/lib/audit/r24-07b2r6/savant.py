# 7b2r6b parts 2 and 3: first to third under two out in the air, Savant's own chance for each play and its throw's mph.   python3 -W ignore savant.py > out/savant.txt
from cells import *; import json,glob
from joint import thrown,BS
def runs_():
    R_=[(x['game_date'],x['entity_id'],x['base_out_text'],x['runner_runs'],x['fielder_runs'],x['result'],x['play_id']) for f in glob.glob('/root/w/br/*.json') for x in json.load(open(f))['data'] if x['base_out_text'].startswith(('Runner 1B, Hold 2B','Runner 2B, Hold 3B'))]
    E=pd.DataFrame(R_,columns='game_date run sit rr fr res play'.split()).drop_duplicates(['play','run','sit']); inv=lambda r:np.select([E.res=='Safe',E.res=='Hold',E.res=='Out'],[1-r/.25,-r/.25,(-r-.75)/.25]); E['pp']=(inv(E.rr)+inv(-E.fr))/2; E['pr']=inv(E.rr); E['pf']=inv(-E.fr); E['kind']=np.where(E.sit.str.startswith('Runner 1B'),'s13','s2h'); return E
def throws():
    T=pd.DataFrame([(r['play_id'],r['fielder_id'],r['year'],r['pos'],r['metric']) for f in glob.glob('/root/w/arm/t/*.json') for r in json.load(open(f))],columns='play fid2 y2 pos2 mph'.split()).dropna(subset=['mph']); return T[T.pos2.between(7,9)].drop_duplicates('play')
def arms():
    A=pd.concat(pd.read_csv(f,encoding='utf-8-sig').assign(y=int(f[-8:-4])) for f in glob.glob('/root/w/lb/arm-*.csv')); return A[['player_id','y','arm_lf','arm_cf','arm_rf','arm_of']].drop_duplicates(['player_id','y']).rename(columns={'player_id':'fid'})
def joined():
    q=M[M.kind.isin(['s13','s2h'])].copy(); q['made']=((q.tried==1)&(q.out==0)); q['res']=np.where(q.out==1,'Out',np.where(q.tried==1,'Safe','Hold')); E=runs_(); q['game_date']=q.game_date.astype(str).str[:10]; q['run']=q['run'].astype(int); key=['game_date','run','kind','res']; one=lambda d:d[d.groupby(key)[key[0]].transform('size')==1]; j=one(q).merge(one(E)[key+['play','pp','pr','pf','sit']],on=key); j=j.merge(throws(),on='play',how='left')
    j['fid']=np.select([j.pos==7,j.pos==8,j.pos==9],[j.fielder_7,j.fielder_8,j.fielder_9]); j=j.merge(arms(),on=['fid','y'],how='left'); j['armf']=np.select([j.pos==7,j.pos==8,j.pos==9],[j.arm_lf,j.arm_cf,j.arm_rf]); j['armf']=j.armf.fillna(j.arm_of); a=np.radians(j.p); j['x']=j.far*np.sin(a); j['yy']=j.far*np.cos(a); j['L_']=np.where(j.kind=='s13',np.hypot(j.x-BS[3][0],j.yy-BS[3][1]),j.far); return j,q,E
if __name__=='__main__':
    j,q,E=joined(); print('Savant lists %d first to third, %d second to home; our plays %d %d, joined %d %d'%((E.kind=='s13').sum(),(E.kind=='s2h').sum(),(q.kind=='s13').sum(),(q.kind=='s2h').sum(),(j.kind=='s13').sum(),(j.kind=='s2h').sum())); print('joined share of outs by field: '+', '.join('%s %d of %d'%(l,((j.kind=='s13')&(j.pos==p)&(j.out==1)&(j.outs<2)&(j.la>=9.5)).sum(),((q.kind=='s13')&(q.pos==p)&(q.out==1)&(q.outs<2)&(q.la>=9.5)).sum()) for p,l in ((7,'left'),(8,'center'),(9,'right'))))
    P=((7,'left'),(8,'center'),(9,'right')); B=[(-1,.05),(.05,.15),(.15,.3),(.3,.5),(.5,.75),(.75,2)]
    for n,k in (('FIRST TO THIRD, air, under two out',(j.kind=='s13')&(j.la>=9.5)&(j.outs<2)),('FIRST TO THIRD, all',(j.kind=='s13')),('SECOND TO HOME, all',j.kind=='s2h')):
        print('== '+n+": by Savant's chance that he makes the base (under .05, .15, .3, .5, .75, over): plays, tries of 100, outs of tries")
        for p,l in P:
            for y in (2024,2025,2026,0):
                x=j[k&(j.pos==p)&((j.y==y)|(y==0))]; print('  %-7s %s '%(l,y or 'all ')+' | '.join('%4d %5.1f %5.1f [%d]'%(len(z),100*z.tried.mean() if len(z) else 0,100*z.out.sum()/max(1,z.tried.sum()),z.out.sum()) for z in [x[(x.pp>=a)&(x.pp<b)] for a,b in B])+' | made it %.1f, Savant %.1f'%(100*x.made.mean(),100*x.pp.mean()))
        for p,l in P: x=j[k&(j.pos==p)]; t=x[x.tried==1]; print('  %-7s chance on tries, middle: safe %.2f, out %.2f; on holds %.2f | tries at under .3: %.1f of 100 tries'%(l,t[t.out==0].pp.median(),t[t.out==1].pp.median(),x[x.tried==0].pp.median(),100*(t.pp<.3).mean()))
    print("== THE THROW'S MPH, first to third, air and ground, under two out (share of plays with one listed), of the arm figure; flight by our own rule at that mph less at the figure, s")
    for p,l in P:
        for n,c in (('held',lambda d:d.tried==0),('safe',lambda d:(d.tried==1)&(d.out==0)),('out',lambda d:d.out==1)):
            x=j[(j.kind=='s13')&(j.outs<2)&(j.pos==p)]; x=x[c(x)]; g=x[x.mph.notna()&x.armf.notna()&(x.mph>40)]; f=thrown(g.L_.values,g.mph.values)-thrown(g.L_.values,g.armf.values) if len(g) else np.zeros(1)
            print('  %-7s %-5s %4d (%.0f of 100 listed): mph %.1f, of figure 25 50 75: %s; feet to third %.0f; flight %+.2f'%(l,n,len(x),100*x.mph.notna().mean(),g.mph.mean(),' '.join('%.2f'%v for v in (g.mph/g.armf).quantile([.25,.5,.75])),g.L_.median(),np.median(f)))
