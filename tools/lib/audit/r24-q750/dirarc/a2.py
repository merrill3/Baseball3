import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from my import *
m,info=mlb(); o=ours(); pk=pd.read_pickle(W+'/o749.pkl'); o['evp']=pk.ev.values; o=o[~o.high].reset_index(drop=True); o['lar']=np.round(o.la)
f=m[m.fair&~m.fterr]
for nm in ('p','p2'):
    print(nm,'fair not in foul territory: pcts .5 1 5 50 95 99 99.5:',T(np.percentile(f[nm].dropna(),[.5,1,5,50,95,99,99.5])),'| beyond 45 of 100: pull %.2f oppo %.2f'%(100*(f[nm]>45).mean(),100*(f[nm]<-45).mean()))
    h=f[(f.hcd>250)]; print('   far balls (hc dist>250): pcts .5 1 99 99.5',T(np.percentile(h[nm].dropna(),[.5,1,99,99.5])),'beyond 45: %.2f'%(100*(h[nm].abs()>45).mean()))
    h=f[(f.ev_=='home_run')]; print('   home runs: pcts .5 1 99 99.5',T(np.percentile(h[nm].dropna(),[.5,1,99,99.5])),'beyond 45: %.2f'%(100*(h[nm].abs()>45).mean()),'n',len(h))
g=m[m.fair&m.fterr]; print('caught in foul territory n',len(g),'|p|>45 std %.1f theirs %.1f ; median |p| %.1f %.1f'%(100*(g.p.abs()>45).mean(),100*(g.p2.abs()>45).mean(),g.p.abs().median(),g.p2.abs().median()))
ng_m=m[m.fair].groupby('y').game.nunique().sum(); ng_o=o.groupby('y').game.nunique().sum(); print('games MLB',ng_m,'ours',ng_o)
# counts per game of hard air balls
q=m[(m.ev>=95)&(m.la>=25)]; print('MLB hard air a game: all tracked-ev %.2f (fair %.2f foul %.2f); with ad %.2f; fair lacking ad of 100 %.1f'%(len(q)/ng_m,q.fair.sum()/ng_m,(~q.fair).sum()/ng_m,q.ad.notna().sum()/ng_m,100*q.ad[q.fair].isna().mean()))
for k in ('evp','ev'):
    q=o[(o[k]>=95)&(o.lar>=25)]; print('ours',k,'hard air a game %.2f: fair(6) %.2f caught foul(7) %.2f line foul(4,5) %.2f glanced %.2f'%(len(q)/ng_o,(q.route==6).sum()/ng_o,(q.route==7).sum()/ng_o,q.route.isin([4,5]).sum()/ng_o,(q.route<=2).sum()/ng_o))
# by season / year
print('MLB fair hard air a game by year',T([ (lambda g:((g.ev>=95)&(g.la>=25)&g.fair).sum()/g.game[g.fair].nunique())(m[m.y==y]) for y in (2024,2025,2026)],'%.2f'),'| ours by season',T([(lambda g:((g.ev>=95)&(g.lar>=25)&(g.route==6)).sum()/g.game.nunique())(o[o.y==y]) for y in (631,632,633,634)],'%.2f'))
# all fair per game, and hard share
print('fair a game: MLB %.1f ours %.1f | fair 95+ share MLB %.1f ours %.1f | fair la>=25 share MLB %.1f ours %.1f | of fair la>=25: 95+ MLB %.1f ours %.1f'%(m.fair.sum()/ng_m,(o.route>=6).sum()/ng_o,100*(m.ev[m.fair]>=95).mean(),100*(o.ev[o.route==6]>=95).mean(),100*(m.la[m.fair]>=25).mean(),100*(o.lar[o.route==6]>=25).mean(),100*(m.ev[m.fair&(m.la>=25)]>=95).mean(),100*(o.ev[(o.route==6)&(o.lar>=25)]>=95).mean()))
