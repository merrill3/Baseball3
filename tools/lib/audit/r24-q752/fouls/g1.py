import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/fouls'); from vlib import *
LE=[-20,0,10,18,25,32,40,50]; LN=('under -20','-20 to 0','0 to 10','10 to 18','18 to 25','25 to 32','32 to 40','40 to 50','50 up')
if __name__=='__main__':
    m=mlb(); oa=ours(False); o=oa[oa.res>0].copy(); GO=oa.groupby('y').game.nunique().sum(); GM=m[m.res==2].groupby('y').game.nunique().sum()
    mt=m[(m.res>0)&m.ev.notna()&m.la.notna()&m.bs.notna()&m.dep.notna()].copy(); DT=np.percentile(mt.dep,[100/3,200/3]); print('MLB depth thirds of touched balls (inches):',np.round(DT,1),'| touched used %d of %d (fouls %d of %d)'%(len(mt),(m.res>0).sum(),(mt.res==1).sum(),(m.res==1).sum()))
    for q in (mt,o): q['l']=np.digitize(q.la,LE); q['d']=np.digitize(q.dep,DT); q['f']=100.*(q.res==1)
    def esh(x):
        y=x.f.values; r=np.bincount(pd.factorize(x.who)[0],y-y.mean()); return np.sqrt((r**2).sum())/len(y)
    def eso(x): g=x.groupby('y').f.mean(); return g.std(ddof=1)/np.sqrt(len(g))
    def emed(x): return boot_m(x,lambda q: np.median(q.ev),25) if len(x)>200 else np.nan
    def eomed(x): g=x.groupby('y').ev.median(); return g.std(ddof=1)/np.sqrt(len(g))
    DN=('ALL DEPTHS','deep, under %.1f'%DT[0],'%.1f to %.1f'%tuple(DT),'far out, %.1f up'%DT[1]); out=[]
    for d in range(-1,3):
        out.append('\n== %s : launch | MLB: touched a game, foul of 100 (err), fouls 10 25 50 75 90 (err of median), 95up of 100 | OURS: same | ours glanced share of fouls, lines-only median'%DN[d+1])
        for j in range(-1,9):
            a=mt if d<0 else mt[mt.d==d]; b=o if d<0 else o[o.d==d]
            if j>=0: a=a[a.l==j]; b=b[b.l==j]
            fa=a[a.res==1]; fb=b[b.res==1]; ln=fb[fb.route>=3]
            out.append('  %-10s | %5.2f %5.1f (%.1f) %s (%.1f) %4.1f | %5.2f %5.1f (%.1f) %s (%.1f) %4.1f | gl %4.1f lines med %5.1f'%('all' if j<0 else LN[j],len(a)/GM,a.f.mean(),esh(a),T(pct(fa.ev)),emed(fa),100*(fa.ev>=95).mean(),len(b)/GO,b.f.mean(),eso(b),T(pct(fb.ev)),eomed(fb),100*(fb.ev>=95).mean(),100*(fb.route<=2).mean(),ln.ev.median() if len(ln)>50 else np.nan))
    s='\n'.join(out); print(s); open('/tmp/claude-0/s/436410762147/scratchpad/v752/fouls/target_table.txt','w').write(s+'\n')
    # (f) what depends on a foul's speed in play
    bip=m[(m.res==2)&m.hcx.notna()&m.la.notna()&m.ev.notna()].copy(); bip['sp']=np.degrees(np.arctan2(bip.hcx-125.42,198.27-bip.hcy)); fo=bip[(bip.sp.abs()>45)]
    r7=o[o.route==7]; 
    print('\n== (f) fielded past the lines (MLB: fielded place past 45 deg; ours: route 7): a game, by launch under 10 / 10-25 / 25 up: MLB %s | ours %s'%(T([((fo.la<10)).sum()/GM,((fo.la>=10)&(fo.la<25)).sum()/GM,(fo.la>=25).sum()/GM],'%.2f'),T([(r7.la<10).sum()/GO,((r7.la>=10)&(r7.la<25)).sum()/GO,(r7.la>=25).sum()/GO],'%.2f')))
    a=fo[fo.la>=25]; b=r7[r7.la>=25]; print('   launch 25 up (caught foul flies, nearly all): ev mean %.1f SD %.1f %s | ours mean %.1f SD %.1f %s ; launch mean MLB %.1f ours %.1f'%(a.ev.mean(),a.ev.std(),T(pct(a.ev)),b.ev.mean(),b.ev.std(),T(pct(b.ev)),a.la.mean(),b.la.mean()))
    air=o[(o.la>=25)&(o.route.isin([4,5,7]))]; eb=np.digitize(air.ev,[70,80,90,100]); print('   ours, air balls (25 up) past the lines: fielded (route 7) of 100 by ev under 70,80,90,100,up: %s ; n a game %s'%(T([100*(air.route[eb==j]==7).mean() for j in range(5)]),T([(eb==j).sum()/GO for j in range(5)],'%.2f')))
    print('   ours routes a game: glanced %.1f, back unglanced %.1f, beaten down %.2f, lines foul %.1f, dropped foul (error) %.3f, fielded past line %.2f ; fair %.1f'%tuple((o.route==k).sum()/GO for k in (1,2,3,4,5,7,6)))
