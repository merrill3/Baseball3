import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/fouls'); from vlib import *
if __name__=='__main__':
    t=time.time(); m=mlb(); print('mlb load s',round(time.time()-t),len(m)); print('by res',m.res.value_counts().sort_index().to_dict(),'tips',int(m.tip.sum()),'blocked',int(m.blocked.sum()))
    for c in ['bs','sl','ad','aa','tl','dep','ix','la','ev','szt','hcx','lsa']: print(c,'present of 100: fair %.1f foul %.1f miss %.1f'%tuple(100*m[c][m.res==j].notna().mean() for j in (2,1,0)))
    print('years',m.y.value_counts().sort_index().to_dict())
    t=time.time(); o=ours(False); print('ours load s',round(time.time()-t),len(o),o.res.value_counts().sort_index().to_dict(),o.route.value_counts().sort_index().to_dict())
    f=m[(m.res==1)]; print('foul no ev or la of 100: %.2f ; no ev %.2f ; no la %.2f ; both miss %.2f'%(100*f[['ev','la']].isna().any(axis=1).mean(),100*f.ev.isna().mean(),100*f.la.isna().mean(),100*f[['ev','la']].isna().all(axis=1).mean()))
    a=m[(m.res==2)&m.ev.notna()&m.la.notna()]; b=m[(m.res==1)&m.ev.notna()&m.la.notna()]
    print('MLB fair median ev %.1f pct %s | foul median %.1f pct %s | all %.1f'%(a.ev.median(),T(pct(a.ev)),b.ev.median(),T(pct(b.ev)),pd.concat([a.ev,b.ev]).median()))
    ot=o[o.res>0]; print('ours fair %s | foul %s | all %.1f'%(T(pct(ot.ev[ot.res==2])),T(pct(ot.ev[ot.res==1])),ot.ev.median()))
