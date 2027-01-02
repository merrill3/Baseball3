# 7b2f57 (745): 717's 75 rows re-counted for MLB: old (must equal 717's), then without each filter word, then the strips by each measure of direction; the steep chop's pin by mark and by track. Counts only.   python3 -I -W ignore count57.py
import os,sys; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_+'/../r24-07b2f48')
from lib48 import *; import lib40; H_=os.path.dirname(os.path.abspath(__file__)); os.makedirs(H_+'/out',exist_ok=True); O=open(H_+'/out/count57.txt','w')
def say(*a): s=' '.join(str(x) for x in a); print(s); O.write(s+'\n')
m=M48(); T0=table(m); pr=open(H_+'/../r24-07b2f48/out/rows.txt').read()
miss=[n for n,l in zip(T0['n'],T0['lv']) if not any(n in L and ('%.1f'%l in L or '%.2f'%l in L) for L in pr.split('\n'))]
say('balls',len(m),'rows',len(T0['n']),'| old values not found in 717\'s rows.txt:',miss)
if '--force' not in sys.argv and len(miss)>0: sys.exit('old differs: stop')
L=[]
for f in sorted(glob.glob(W+'bip/bip-*.csv')):
    d=pd.read_csv(f,encoding='utf-8-sig',usecols='launch_angle launch_speed des home_team events bb_type game_pk at_bat_number'.split()); d=d[d.launch_angle.notna()&d.launch_speed.notna()&(d.launch_angle<10)&(d.home_team!='COL')]; s=d.des.fillna('').str.lower()
    L.append(pd.DataFrame(dict(gp=d.game_pk,ab=d.at_bat_number,ev9=d.launch_speed,bunt=s.str.contains('bunt'),e9=d.events,bb=d.bb_type,adv=s.str.contains(r'\b(?:sharply|softly)\b'),defl=s.str.contains('deflected by'),airw=s.str.contains(r'\b(?:lines|flies|pops) (?:out|into)'))))
a=pd.concat(L,ignore_index=True).drop_duplicates(['gp','ab'],keep='last'); two=['grounded_into_double_play','double_play','triple_play','sac_bunt_double_play','strikeout_double_play','sac_fly_double_play']; none=['single','double','triple','home_run','field_error','fielders_choice','catcher_interf']
a['outs9']=np.select([a.e9.isin(two),a.e9.isin(none)],[2,0],1)
say('\nThe word on plays that made no out, one, two (events), of 100 (balls):')
for n,q,w in (('sharply, softly (in no row)',~a.bunt,'adv'),('bunt (out of every row)',a.bunt|~a.bunt,'bunt'),('deflected by',~a.bunt,'defl'),('lines/flies/pops out or into',~a.bunt,'airw')): say(' ',n,' '.join('%d: %.2f (%d)'%(o,100*a[q&(a.outs9==o)][w].mean(),(q&(a.outs9==o)).sum()) for o in (0,1,2)))
say('  sacrifice bunts by events without the word bunt:',int((a.e9.isin(['sac_bunt','sac_bunt_double_play'])&~a.bunt).sum()))
x=a[~a.bunt].reset_index(drop=True); assert len(x)==len(m) and (x.ev9.values==m.ev.values).all()
def frame(air=None,end=None,g=None):
    z=m.copy()
    if air is not None: z['air']=air
    if end is not None: z['end']=end
    if g is not None: z['g']=g
    lib40._m=mlb=z; h=hisM(); z['k5']=-1; z.loc[h.index[~h.index.duplicated()],'k5']=h.k; z['fd']=z.index.isin(FD(z).index)
    if end is not None:
        st=(z.end==3)&z.turn&(z.men==2); z['gone']=z.went&~st; z['o2']=z.out2&z.gone; z['fl']=z.gone&(z.e=='fielders_choice'); z['fp']=z.fl&(z.cls>0)&z.far; fe=z.e=='field_error'
        for p_,_n in MP: z['G%d'%p_]=(z.end==p_)&fe&(z.ch==p_)&~z.thrw.astype(bool); z['T%d'%p_]=(z.end==p_)&fe&(z.ch==p_)&z.thrw.astype(bool)
    return z
safe=~m.hit&(m.e!='field_error'); V={}
V['bb_type for "lines, flies, pops"']=frame(air=(x.bb!='ground_ball')&x.bb.notna()&safe)
V['no "deflected by"']=frame(end=m.man)
V['strips by the mark alone']=frame(g=dg(m.x,m.z))
say('caught in the air by the word %d, by bb_type %d, both %d'%(m.air.sum(),V['bb_type for "lines, flies, pops"'].air.sum(),(m.air&V['bb_type for "lines, flies, pops"'].air).sum()))
for n,z in V.items():
    t=table(z); k=(t['lv']-T0['lv'])/T0['er']; say('\n%s: rows changed %d, past one error %d, past two %d'%(n,(np.abs(k)>1e-9).sum(),(np.abs(k)>1).sum(),(np.abs(k)>2).sum()))
    for i in np.argsort(-np.abs(k))[:12]:
        if abs(k[i])>.5 or n.startswith('strips') and abs(k[i])>1e-9: say('  %s %s: old %.2f (%.2f) new %.2f (%.2f) %+.1f errors'%(T0['g'][i],T0['n'][i],T0['lv'][i],T0['er'][i],t['lv'][i],t['er'][i],k[i]))
say('\nWhere a strip ball\'s direction comes from: tracked %.1f, a like play\'s %.1f, the mark %.1f of 100'%tuple(100*np.array([m.trk.mean(),(m.man.between(3,6)&~m.trk).mean(),(~m.trk&~m.man.between(3,6)).mean()])))
say('first base\'s balls dropped for no place (d1 missing): %d'%(mlb40().d1.isna()&(m.end==3)).sum())
# the steep chop's pin (fit20.py): feet had, 10th 50th 90th
say('\nFeet had on balls under 70 mph, launch -36 and under (BALL.push.grip\'s pin): by the mark as used; the four by the tracked point (others\' feet moved by his mean gap), pitcher and catcher still by the mark')
q=m[(m.ev<70)&(m.la<=-36)&(m.man>0)&m.x.notna()].copy(); q['r']=np.hypot(q.x,q.z); ok=q.man.between(3,6)&(q.pos==q.man)&q.tx.notna(); q['t']=np.hypot(q.tx,q.ty); gap=(q.t-q.r)[ok].groupby(q.man[ok]).agg(['mean','std','size'])
say('  tracked less mark by man: '+', '.join('%d %+.1f (%.1f) n %d of %d'%(p,r['mean'],r['std']/r['size']**.5,r['size'],(q.man==p).sum()) for p,r in gap.iterrows())); q['n']=np.where(ok,q.t,q.r+q.man.map(gap['mean']).fillna(0))
P=[10,50,90]; rng=np.random.default_rng(1); pc_=lambda v:np.percentile(v,P)
def er(v,y): v=np.asarray(v); return np.maximum(np.std([pc_(rng.choice(v,len(v))) for _ in range(60)],0),np.std([pc_(v[y==u]) for u in sorted(set(y))],0,ddof=1)/3**.5)
big=0
for b,(lo_,hi) in enumerate(((-50.5,-36),(-65.5,-50.5),(-99,-65.5))):
    for s,(c,d) in enumerate(((0,40),(40,50),(50,60),(60,70))):
        z=q[(q.la<=hi)&(q.la>lo_)&(q.ev>=c)&(q.ev<d)]
        if len(z)<30: continue
        o,n,e=pc_(z.r),pc_(z.n),er(z.r.values,z.y.values); en=er(z.n.values,z.y.values); big+=(np.abs(n-o)>e).sum()
        say('  launch %g to %g, %d to %d mph (%d; the four %.0f of 100): old %s, new %s'%(lo_,hi,c,d,len(z),100*z.man.between(3,6).mean(),' '.join('%.0f (%.1f)'%u for u in zip(o,e)),' '.join('%.0f (%.1f)'%u for u in zip(n,en))))
say('  numbers past one error: %d'%big)
