import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/fouls'); from vlib import *
LE=[-20,0,10,18,25,32,40,50]; LN=('under -20','-20 to 0','0 to 10','10 to 18','18 to 25','25 to 32','32 to 40','40 to 50','50 up')
def wq(v,w,p):
    i=np.argsort(v); v=v[i]; w=w[i]; c=np.cumsum(w)-w/2; c/=w.sum(); return np.interp(np.array(p)/100,c,v)
if __name__=='__main__':
    m=mlb(); oa=ours(False); o=oa[oa.res>0].copy(); GO=oa.groupby('y').game.nunique().sum(); GM=m[m.res==2].groupby('y').game.nunique().sum()
    a=m[(m.res==2)&m.ev.notna()&m.la.notna()].copy(); b=o[o.res==2].copy(); a['l']=np.digitize(a.la,LE); b['l']=np.digitize(np.round(b.la),LE)
    print('== C1 FAIR by launch: a game MLB, ours | median MLB (batter SD), ours (season err) | gap 10 25 50 75 90 | 95up of 100 MLB, ours | mean gap, SD MLB, ours')
    for j in range(-1,9):
        x=a if j<0 else a[a.l==j]; y=b if j<0 else b[b.l==j]; e=boot_m(x,lambda q: np.median(q.ev),25); eo=seas(y,lambda q: np.median(q.ev))
        print('  %-10s %5.1f %5.1f | %5.1f (%.2f) %5.1f (%.2f) | %s | %4.1f %4.1f | %+.1f, %4.1f %4.1f'%('all' if j<0 else LN[j],len(x)/GM,len(y)/GO,x.ev.median(),e,y.ev.median(),eo,T(pct(y.ev)-pct(x.ev),'%+.1f'),100*(x.ev>=95).mean(),100*(y.ev>=95).mean(),y.ev.mean()-x.ev.mean(),x.ev.std(),y.ev.std()))
    print('  launch rounding check: ours 40 to 50 a game with raw la %.2f, rounded la %.2f'%(((o.res==2)&(o.la>=40)&(o.la<50)).sum()/GO,(b.l==7).sum()/GO))
    # P(foul | squared-up ratio, bat direction)
    mt=m[(m.res>0)&m.ev.notna()&m.bs.notna()&m.dep.notna()].copy(); SE=[.5,.6,.7,.8,.9]
    print('\n== foul of 100 touched (with readings) by exit speed / most: under .5, .6, .7, .8, .9, up ; (share of touched in the step)')
    for lab,q in (('MLB',mt),('ours',o)):
        for an,mask in (('bat within 10 deg of the middle',q.ad.abs()<10),('bat 10 to 20 off',(q.ad.abs()>=10)&(q.ad.abs()<20)),('bat 20 up off',q.ad.abs()>=20)):
            x=q[mask]; s=np.digitize(x.sq,SE); print('  %-5s %-32s %s | (%s)'%(lab,an,T([100*(x.res[s==j]==1).mean() for j in range(6)]),T([100*(s==j).mean() for j in range(6)])))
    x=o[(o.ad.abs()<10)]; s=np.digitize(x.sq,SE); print('  ours, middle: of which glanced          %s'%T([100*(x.route[s==j]<=2).mean() for j in range(6)]))
    # by year stability
    f=m[(m.res==1)&m.ev.notna()]; print('\nMLB fouls by year: median %s ; 90th %s ; la median %s ; foul of touched %s ; unread %s'%(T([f.ev[f.y==y].median() for y in (2024,2025,2026)]),T([np.percentile(f.ev[f.y==y],90) for y in (2024,2025,2026)]),T([f.la[f.y==y].median() for y in (2024,2025,2026)]),T([100*((m.res==1)&(m.y==y)).sum()/((m.res>0)&(m.y==y)).sum() for y in (2024,2025,2026)]),T([100*m.ev[(m.res==1)&(m.y==y)].isna().mean() for y in (2024,2025,2026)])))
    # C3 like for like: MLB fouls reweighted to the by-lines fouls' mix of bat direction (8) x launch (9)
    fr=m[(m.res==1)&m.ev.notna()&m.la.notna()&m.bs.notna()].copy(); of=o[o.res==1]; ln=of[of.route>=3]; gl=of[of.route<=2]
    AE=[-30,-20,-10,0,10,20,30]; cm=np.digitize(fr.ad,AE)*9+np.digitize(fr.la,LE)
    for lab,q in (('by the lines',ln),('glanced',gl),('all ours fouls',of)):
        co=np.digitize(q.ad,AE)*9+np.digitize(q.la,LE); tgt=np.bincount(co,minlength=72)/len(co); src=np.bincount(cm,minlength=72)/len(cm); w=np.where(src[cm]>0,tgt[cm]/np.maximum(src[cm],1e-12),0)
        def fn(x,cm_=None):
            c=np.digitize(x.ad,AE)*9+np.digitize(x.la,LE); s=np.bincount(c,minlength=72)/len(c); ww=np.where(s[c]>0,tgt[c]/np.maximum(s[c],1e-12),0); return np.r_[wq(x.ev.values,ww,PC),100*(ww*(x.ev.values>=95)).sum()/ww.sum()]
        v=fn(fr); e=boot_m(fr,fn,25)
        print('C3 like for like: ours %-14s 10 25 50 75 90: %s, 95up %.1f | MLB fouls with the same bat direction x launch mix: %s (median err %.2f), 95up %.1f (%.1f) | gap at median %+.1f ; MLB cells missing weight %.3f'%(lab,T(pct(q.ev)),100*(q.ev>=95).mean(),T(v[:5]),e[2],v[5],e[5],q.ev.median()-v[2],tgt[src==0].sum()))
    # add depth to the mix: bat direction is tied to depth, so use direction x launch x bat speed step
