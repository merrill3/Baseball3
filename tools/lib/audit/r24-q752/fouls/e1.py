import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/fouls'); from vlib import *
if __name__=='__main__':
    m=mlb(); oa=ours(False); o=oa[oa.res>0].copy(); GO=oa.groupby('y').game.nunique().sum(); GM=m[m.res==2].groupby('y').game.nunique().sum()
    f=m[m.res==1]; fr=f[f.ev.notna()&f.la.notna()&f.bs.notna()&f.dep.notna()].copy(); sc=len(f)/len(fr); sc2=len(f)/f.bs.notna().sum(); print('MLB fouls with ev, la and bat tracking: %.1f of 100 (scale x%.3f to all fouls if the unread are typical; x%.3f if the unread carry no hard ball)'%(100/sc,sc,sc2))
    of=o[o.res==1].copy(); AE=[-20,-7,7,20]; AN=('opp past -20','-20..-7','-7..7','7..20','pull past 20'); DE=[24,36]; DN=('deep <24','24-36','far 36+')
    for q in (fr,of): q['a']=np.digitize(q.ad,AE); q['d']=np.digitize(q.dep,DE); q['h']=q.ev>=95
    GMy={y:m[(m.res==2)&(m.y==y)].game.nunique() for y in (2024,2025,2026)}; GOy={y:oa[oa.y==y].game.nunique() for y in (631,632,633,634)}
    def pg(q,mask,Gy):
        v=np.array([mask[(q.y==y).values].sum()/Gy[y] for y in Gy]); return v.mean(),v.std(ddof=1)/np.sqrt(len(v))
    print('\n== 95-up fouls A GAME by bat direction x depth: MLB as read (x%.2f if unread typical) | ours lines | ours glanced   (error: years/seasons)'%sc)
    for a in range(5):
        for d in range(3):
            x=(fr.a==a)&(fr.d==d); y=(of.a==a)&(of.d==d); l=(of.route>=3).values
            r=[pg(fr,(x&fr.h).values,GMy),pg(of,(y&of.h).values&l,GOy),pg(of,(y&of.h).values&~l,GOy)]
            print('  %-13s %-9s MLB %.2f (%.2f) | lines %.2f (%.2f) | glanced %.2f (%.2f)   || all fouls a game: MLB %.1f lines %.1f glanced %.1f'%(AN[a],DN[d],r[0][0],r[0][1],r[1][0],r[1][1],r[2][0],r[2][1],x.sum()/GM,(y.values&l).sum()/GO,(y.values&~l).sum()/GO))
    for a in range(5):
        x=(fr.a==a); y=(of.a==a); l=(of.route>=3).values; print('  %-13s ALL depths  MLB %.2f | lines %.2f | glanced %.2f'%(AN[a],(x&fr.h).sum()/GM,((y&of.h).values&l).sum()/GO,((y&of.h).values&~l).sum()/GO))
    print('  total: MLB %.2f | lines %.2f | glanced %.2f'%(fr.h.sum()/GM,(of.h.values&(of.route>=3).values).sum()/GO,(of.h.values&(of.route<=2).values).sum()/GO))
    # lines-only fouls beside MLB fouls: by bat direction x launch class: median, 90th
    LE=[-20,10,32,50]; LN=('under -20','-20..10','10..32','32..50','50 up')
    for q in (fr,of): q['l']=np.digitize(q.la,LE)
    print('\n== exit speed 10/50/90 by bat direction x launch: MLB fouls | ours lines-only | ours glanced ; a game each')
    for a in range(5):
        for l in range(5):
            x=fr[(fr.a==a)&(fr.l==l)]; y=of[(of.a==a)&(of.l==l)]; ln=y[y.route>=3]; g=y[y.route<=2]
            print('  %-13s %-9s MLB %s (%.2f a game) | lines %s (%.2f) | glanced %s (%.2f)'%(AN[a],LN[l],T(pct(x.ev,[10,50,90])),len(x)/GM,T(pct(ln.ev,[10,50,90])) if len(ln)>100 else '   ..',len(ln)/GO,T(pct(g.ev,[10,50,90])),len(g)/GO))
    # lines-only by depth thirds
    print('\n== by depth third and pitch kind: MLB fouls | ours lines | ours glanced: 10 25 50 75 90, squared share')
    for d in range(3):
        for k in range(3):
            x=fr[(fr.d==d)&(fr.kind==k)]; y=of[(of.d==d)&(of.kind==k)]; ln=y[y.route>=3]; g=y[y.route<=2]
            print('  %-9s kind %d  MLB %s sq %4.1f | lines %s sq %4.1f | glanced %s sq %4.1f'%(DN[d],k,T(pct(x.ev)),100*(x.sq>=.8).mean(),T(pct(ln.ev)),100*(ln.sq>=.8).mean(),T(pct(g.ev)),100*(g.sq>=.8).mean()))
