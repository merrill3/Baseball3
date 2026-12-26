# Does playing time follow hitting? Hitters by plate appearances (average, on-base, slugging, wOBA), then: does the first half's hitting, and which part of it, decide the second half's plate appearances? MLB beside our seasons (state.md 517b).   python3 -I playtime.py NAME=DIR,DIR,DIR ..
import sys,glob,numpy as np,pandas as pd
W={'walk':.69,'hit_by_pitch':.72,'single':.88,'double':1.25,'triple':1.58,'home_run':2.04}; TB={'single':1,'double':2,'triple':3,'home_run':4}; K={'strikeout','strikeout_double_play'}
OUT=K|{'field_out','grounded_into_double_play','force_out','double_play','field_error','fielders_choice','fielders_choice_out','triple_play'}; AB=OUT|set(TB); PA=AB|{'walk','hit_by_pitch','sac_fly'}
def read(ps):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=['game_pk','game_date','batter','events'],low_memory=False) for p in ps]); d=d[d.events.isin(PA)]; e=d.events
    d['pa']=1; d['ab']=e.isin(AB); d['h']=e.isin(set(TB)); d['ob']=e.isin(set(W)); d['tb']=e.map(TB).fillna(0); d['w']=e.map(W).fillna(0); return d
def rates(q): return [q.h/q.ab,q.ob/q.pa,q.tb/q.ab,q.w/q.pa]
C=['pa','ab','h','ob','tb','w']
def one(ps):
    d=read(ps); g=d.groupby('batter')[C].sum().sort_values('pa',ascending=False); A=np.array([rates(g.iloc[a:b].sum()) for a,b in((0,90),(90,180),(180,270),(270,360),(360,2000))])
    s=np.sort(d.game_date.unique()); m=s[len(s)//2]; x=d[d.game_date<m].groupby('batter')[C].sum(); y=d[d.game_date>=m].groupby('batter')[C].sum().reindex(x.index).fillna(0)
    q=(x.pa>=120); x,y=x[q],y[q]; r=rates(x); w=r[3]; keep=y.pa/x.pa*x.pa.sum()/y.pa.sum()
    # equal first-half playing time: what is left of the second half's after a line on the first's
    f=np.polyfit(x.pa,y.pa,1); left=y.pa-np.polyval(f,x.pa); T=pd.qcut(w,5,labels=False); G=[[w[T==t].mean(),left[T==t].mean(),y[T==t].w.sum()/max(1,y[T==t].pa.sum())] for t in range(5)]
    return A,np.array(G),[np.corrcoef(v,left)[0,1] for v in r],len(x)
for k,L in [('MLB',[sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)) for y in(2024,2025,2026)])]+[(a.split('=')[0],[glob.glob(p+'/pitches-*') for p in a.split('=')[1].split(',')]) for a in sys.argv[1:]]:
    R=[one(p) for p in L]; A=np.mean([r[0] for r in R],0); G=np.mean([r[1] for r in R],0); c=np.mean([r[2] for r in R],0); print(k); print('  by plate appearances: average, on-base, slugging, wOBA')
    for l,v in zip(('1-90','91-180','181-270','271-360','rest'),A): print('   %-8s '%l+' '.join('%.3f'%z for z in v))
    print('  first half (120+ PA, %d hitters), fifths by wOBA: wOBA then | second-half PA above or below what the first half promises | wOBA after'%np.mean([r[3] for r in R])); [print('   %.3f  %+5.0f  %.3f'%tuple(v)) for v in G]
    print('  what goes with more second-half PA (correlation): average %.2f on-base %.2f slugging %.2f wOBA %.2f'%tuple(c))
