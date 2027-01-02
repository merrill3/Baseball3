import pandas as pd, numpy as np, glob, csv, sys
j=pd.read_pickle('/root/w/j.pkl')
j=j[(j.launch_angle<10)&(j.out==1)&j.hc_x.notna()&j.ix.notna()&j.mph.notna()].copy()
j['sd']=np.hypot(j.sx+7,j.sy-6.5); j['td']=np.hypot(j.ix+7,j.iy-6.5); j['hd']=2.375*np.hypot(j.hc_x-126,205-j.hc_y)
j['band']=pd.cut(j.mph,[0,75,95,200],labels=['<75','75-95','95+'],right=False)
print('outs',len(j),'by pos',j.pos.value_counts().sort_index().to_dict())
print('\nA. in front of the start (ft, + = came in), median [mean], tracked | hand mark | n')
for p in (3,4,5,6):
    for b in ('<75','75-95','95+'):
        d=j[(j.pos==p)&(j.band==b)]
        print(' pos %d %-6s tracked %+5.1f [%+5.1f] | hand %+5.1f [%+5.1f] | hand less tracked depth %+5.1f | n %d'%(p,b,(d.sd-d.td).median(),(d.sd-d.td).mean(),(d.sd-d.hd).median(),(d.sd-d.hd).mean(),(d.hd-d.td).mean(),len(d)))
# near him only: fielder moved under 15 ft by the tracked distance
print('\nA2. the same on balls within 15 ft of him (tracked ft<15), 95+ only')
for p in (4,5,6):
    d=j[(j.pos==p)&(j.band=='95+')&(j.ft<15)]
    print(' pos %d tracked %+5.1f | hand %+5.1f | n %d'%(p,(d.sd-d.td).mean(),(d.sd-d.hd).mean(),len(d)))
# B. by park
gp={}
for f in glob.glob('/root/w/bip/bip-*.csv'):
    r=csv.reader(open(f,encoding='utf-8-sig')); h=next(r); a=h.index('game_pk'); b=h.index('home_team')
    for row in r:
        if row[a] not in gp: gp[row[a]]=row[b]
j['park']=j.game_pk.astype(int).astype(str).map(gp)
print('\nB. by park (30 parks): SD of the park means, ft; sampling error of a park mean; true spread')
for p in (4,5,6,3):
    d=j[(j.pos==p)&j.park.notna()]
    g=d.groupby('park').agg(n=('td','size'),t=('td','mean'),h=('hd','mean'),s=('sd','mean'),ts=('td','std'),hs=('hd','std'),ss=('sd','std'))
    g=g[g.n>=150]
    def tru(m,s): 
        se2=((s**2)/g.n).mean(); return m.std(), se2**.5, max(m.var()-se2,0)**.5
    a=tru(g.t,g.ts); b=tru(g.h,g.hs); c=tru(g.s,g.ss)
    print(' pos %d parks %d | tracked SD %.1f (err %.1f) true %.1f | hand SD %.1f (err %.1f) true %.1f | start SD %.1f true %.1f | corr tracked~start %.2f, hand~start %.2f, hand~tracked %.2f | hand less tracked by park: min %.1f max %.1f'%(p,len(g),a[0],a[1],a[2],b[0],b[1],b[2],c[0],c[2],np.corrcoef(g.t,g.s)[0,1],np.corrcoef(g.h,g.s)[0,1],np.corrcoef(g.h,g.t)[0,1],(g.h-g.t).min(),(g.h-g.t).max()))
# by year, the gap
print('\nC. hand less tracked depth, mean by year')
for p in (3,4,5,6): print(' pos',p,{int(y):round(float(v),1) for y,v in j[j.pos==p].groupby('y').apply(lambda d:(d.hd-d.td).mean()).items()})
