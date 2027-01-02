import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/fouls'); from vlib import *
if __name__=='__main__':
    m=mlb(); o=ours(True)
    f=m[m.res==1].copy(); f['mis']=f.ev.isna(); fa=m[m.res==2]
    print('fouls %d ; no ev %.2f of 100 ; no bat tracking %.2f ; of those with no bat tracking, no ev %.1f ; with bat tracking, no ev %.2f'%(len(f),100*f.mis.mean(),100*f.bs.isna().mean(),100*f.mis[f.bs.isna()].mean(),100*f.mis[f.bs.notna()].mean()))
    print('la present but ev missing: %d ; ev present la missing: %d'%((f.la.notna()&f.ev.isna()).sum(),(f.la.isna()&f.ev.notna()).sum()))
    print('by year no ev:',' '.join('%d: %.1f'%(y,100*g.mis.mean()) for y,g in f.groupby('y')))
    def tab(c,E,lab=None):
        b=np.digitize(f[c],E); b=np.where(f[c].isna(),-1,b)
        print('  no ev of 100 by %-6s edges %s :'%(c,E),' '.join('%.1f'%(100*f.mis[b==j].mean()) for j in range(len(E)+1)),'| n',' '.join('%d'%((b==j).sum()) for j in range(len(E)+1)))
    tab('bs',[55,60,65,70,75,80]); tab('dep',[12,18,24,30,36,42,48]); tab('ad',[-30,-20,-10,0,10,20,30]); tab('aa',[-10,0,10,20,30]); tab('tl',[22,28,34,40]); tab('z',[1.5,2,2.5,3,3.5]); tab('ins',[-.6,-.2,.2,.6]); tab('mph',[80,85,90,95]); tab('st',[.5,1.5]); tab('kind',[.5,1.5]); tab('sl',[6,6.5,7,7.5,8])
    # recorded readings: ranges
    g=f[~f.mis]
    print('\nMLB foul readings: ev min %.1f, 0.1 1 5th pct %s ; share under 40: %.2f, under 50: %.2f, under 60: %.2f ; fair: under 40 %.2f under 50 %.2f under 60 %.2f'%(g.ev.min(),T(pct(g.ev,[.1,1,5])),100*(g.ev<40).mean(),100*(g.ev<50).mean(),100*(g.ev<60).mean(),100*(fa.ev<40).mean(),100*(fa.ev<50).mean(),100*(fa.ev<60).mean()))
    of=o[o.res==1]; og=of[of.route<=2]; ol=of[of.route>=3]
    print('ours foul: under 40 %.2f under 50 %.2f under 60 %.2f ; glanced %.2f %.2f %.2f ; lines %.2f %.2f %.2f'%(100*(of.ev<40).mean(),100*(of.ev<50).mean(),100*(of.ev<60).mean(),100*(og.ev<40).mean(),100*(og.ev<50).mean(),100*(og.ev<60).mean(),100*(ol.ev<40).mean(),100*(ol.ev<50).mean(),100*(ol.ev<60).mean()))
    E=np.arange(-90,91,10)
    def hist(v): h=np.histogram(v[~np.isnan(v)],E)[0]; return 100*h/h.sum()
    print('\nlaunch histogram, of 100, 10-degree steps from -90:')
    for lab,v in (('MLB fair',fa.la.values),('MLB foul',g.la.values),('ours fair',o.la[o.res==2].values),('ours foul',of.la.values),('ours glanced',og.la.values),('ours lines',ol.la.values)): print('  %-12s'%lab,' '.join('%4.1f'%x for x in hist(v)),'| min %.0f max %.0f'%(np.nanmin(v),np.nanmax(v)))
    print('MLB foul la: share exactly at integers %.3f ; ev decimal share nonzero %.3f'%((g.la==np.round(g.la)).mean(),(np.abs(g.ev*10-np.round(g.ev*10))<1e-6).mean()))
    # most frequent (ev, la) pairs among fouls
    vc=g.groupby(['ev','la']).size().sort_values(ascending=False); print('most frequent foul (ev,la) pair counts: top5',vc.values[:5].tolist(),'of',len(g),'; pairs holding >20 rows:',int((vc>20).sum()),'rows in them',int(vc[vc>20].sum()))
    vc2=fa[fa.ev.notna()].groupby(['ev','la']).size().sort_values(ascending=False); print('fair: top5',vc2.values[:5].tolist(),'; pairs >20:',int((vc2>20).sum()),'rows in them',int(vc2[vc2>20].sum()))
    # ev by la step median for fouls: low-ev x la joint: share of fouls in ev<60 by la bin
    print('\nMLB foul: median ev and 10th by 10-deg launch step:'); b=np.digitize(g.la,E[1:-1])
    print('  ',' '.join('%5.1f'%np.median(g.ev[b==j]) if (b==j).sum()>50 else '   ..' for j in range(18)))
    print('  ',' '.join('%5.1f'%np.percentile(g.ev[b==j],10) if (b==j).sum()>50 else '   ..' for j in range(18)))
    b=np.digitize(of.la,E[1:-1]); print('ours foul:'); print('  ',' '.join('%5.1f'%np.median(of.ev[b==j]) if (b==j).sum()>50 else '   ..' for j in range(18)));print('  ',' '.join('%5.1f'%np.percentile(of.ev[b==j],10) if (b==j).sum()>50 else '   ..' for j in range(18)))
