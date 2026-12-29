# 7b2x part 4, item 2: is he running? Two witnesses: the full count (his gain in first to third), and Retrosheet's own mark in the pitch string, ">" (runner going on the pitch).   python3 -I -W ignore going.py > out/going.txt
import pandas as pd,numpy as np,re
R=pd.read_pickle('/root/w/retro.pkl'); R=R[(R.type=='regular')].copy(); e=R.ev.str.replace(r'[!?#]','',regex=True); R['pit']=R.pit.fillna('').astype(str)
R['go']=R.pit.str.contains(r'>[*]?[XY]$'); inplay=R.pit.str.contains(r'[XY]$')
last=R.pit.str.contains(r'>[*]?.$')
sb=e.str.match(r'(SB|CS|POCS)')|e.str.contains(r'\+(?:SB|CS|POCS)')
print('steals and caught, plays whose last pitch carries the mark, by year',{y:'%d of %d'%(last[sb&(R.y==y)].sum(),(sb&(R.y==y)).sum()) for y in (2024,2025,2026)})
print('marks before a ball in play',R[inplay&R.go].groupby('y').size().to_dict(),'marks before a foul',R.pit.str.count(r'>[*]?F').groupby(R.y).sum().to_dict())
bu=e.str.contains(r'/B[GPLF]?(?:\d|/|\.|$|-|S|\+)')|e.str.contains('/SH'); q=R[inplay&~bu&R.occ.isin([1,5])].copy(); q['full']=q.cnt=='32'
q['third']=q.ends.map(lambda d:d.get(1,1) in (3,4)); s=q[e[q.index].str.match(r'S\d?(?:/|\.|$)')]
print('\nfirst to third on a single, second empty: rate (n)'); T={}
for o in (0,1,2):
    for f in (False,True):
        x=s[(s.outs==o)&(s.full==f)]; T[o,f]=(x.third.mean(),len(x)); print(' out',o,'full' if f else 'other','%.3f (%d)'%T[o,f],'by year',x.groupby('y').third.mean().round(3).to_dict())
g2=T[2,True][0]-T[2,False][0]; s2=np.sqrt(sum(p*(1-p)/n for p,n in (T[2,True],T[2,False])))
for o in (0,1):
    d=T[o,True][0]-T[o,False][0]; sd=np.sqrt(sum(p*(1-p)/n for p,n in (T[o,True],T[o,False]))); r=d/g2; print(' full count, out %d: gain %.3f (%.3f), two out %.3f (%.3f): running on %.2f (%.2f)'%(o,d,sd,g2,s2,r,abs(r)*np.hypot(sd/d,s2/g2)))
    for y in (2024,2025,2026):
        z=s[s.y==y]; m=lambda o,f:z[(z.outs==o)&(z.full==f)].third.mean(); print('    ',y,round((m(o,True)-m(o,False))/(m(2,True)-m(2,False)),2))
print('\nthe mark on balls in play, man on first, second empty: of 100'); print((100*q.groupby(['outs','full','y']).go.mean()).round(1).unstack().to_string())
print('the mark, first to third on a single under two out: marked, not', s[(s.outs<2)].groupby('go').third.agg(['mean','size']).round(3).to_dict('index'))
# doubled off by the mark
q=R[inplay&~bu&((R.occ&1)==1)&(R.outs<2)&(R.bend==0)].copy(); ev=e[q.index]; L=ev.str.extract(r'/(?:FL/|SF/|FDP/|[LFP]?[GBU]?DP/|TP/|DP/|NDP/|FL)*([LFP])')[0]; q['l']=L.fillna(ev.str.extract(r'/([LFP])\d')[0]); q=q[q.l.notna()&~ev.str.contains(r'/G')]
q['inf']=ev.str.match(r'[1-6]'); q['d']=ev.str.contains(r'1X1')|ev.str.split('/').str[0].str.contains(r'\(1\)')
q['k']=np.where(q.l=='L',np.where(q.inf,'liner INF','liner OF'),np.where(q.inf,'fly or pop INF','fly OF'))
print('\ndoubled off first by the mark, by kind (codes):'); print(q.groupby(['k','go']).d.agg(['sum','size']).assign(per100=lambda t:(100*t['sum']/t['size']).round(2)).to_string()); print('by year, marked'); print(q[q.go].groupby(['k','y']).d.agg(['sum','size']).unstack().to_string())
z=q[q.d]; print('of all doubled off first, marked going: %d of %d'%(z.go.sum(),len(z)))
q[q.go|q.d][['gid','inn','half','bat','k','go','d']].to_pickle('/root/w/go.pkl')
