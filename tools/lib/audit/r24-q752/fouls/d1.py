import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/fouls'); from vlib import *
LE=[-20,0,10,18,25,32,40,50]; LN=('under -20','-20 to 0','0 to 10','10 to 18','18 to 25','25 to 32','32 to 40','40 to 50','50 up')
if __name__=='__main__':
    m=mlb(); oa=ours(False); p=pd.read_pickle(W+'/o752.pkl'); assert len(p)==len(oa) and np.abs(p.bs.values-oa.bs.values).max()<1e-6 and np.nanmax(np.abs(p.ev.values-oa.ev.values))<1e-6; oa['evp']=p.evp.values
    o=oa[oa.res>0].copy(); GO=oa.groupby('y').game.nunique().sum(); GM=m[m.res==2].groupby('y').game.nunique().sum(); GM2=m.groupby('y').game.nunique().sum(); print('games: ours %d, MLB (with a ball in play) %d, any swing %d'%(GO,GM,GM2))
    f=m[(m.res==1)]; fr=f[f.ev.notna()&f.la.notna()]; of=o[o.res==1].copy(); gl=(of.route<=2).values
    print('MLB fouls a game %.1f, with reading %.1f ; ours %.1f (glanced %.1f, lines %.1f)'%(len(f)/GM,len(fr)/GM,len(of)/GO,gl.sum()/GO,(~gl).sum()/GO))
    def line(lab,v,G,n=None): v=np.asarray(v,float); print('  %-46s a game %5.1f | mean %5.1f SD %4.1f | %s | 95 up: of 100 %4.1f, a game %5.2f | 100 up a game %4.2f | under 60 of 100 %4.1f'%(lab,(len(v) if n is None else n)/G,v.mean(),v.std(),T(pct(v)),100*(v>=95).mean(),(v>=95).sum()/G,(v>=100).sum()/G,100*(v<60).mean()))
    print('\n== FOULS, whole: 10 25 50 75 90')
    line('MLB, with a reading',fr.ev,GM); line('ours as written',of.ev,GO); line('ours paid (session cache evp)',of.evp,GO); line('ours glanced as written',of.ev[gl],GO); line('ours glanced paid',of.evp[gl],GO); line('ours by the lines',of.ev[~gl],GO)
    print('  hard fouls a game by season, ours as written:',' '.join('%.2f'%((x.ev>=95).sum()/oa[oa.y==y].game.nunique()) for y,x in of.groupby('y')),'| lines only:',' '.join('%.2f'%((x.ev[x.route>=3]>=95).sum()/oa[oa.y==y].game.nunique()) for y,x in of.groupby('y')),'| MLB by year:',' '.join('%.2f'%((x.ev>=95).sum()/m[(m.y==y)&(m.res==2)].game.nunique()) for y,x in fr.groupby('y')))
    # what the written speed is: ratio written / paid, by |x| off-centre
    g=of[gl]; print('\n== glanced: written less paid, mph: mean %.1f ; 10 25 50 75 90: %s ; share written>paid %.1f ; written/top mean %.3f, paid/top %.3f ; fair ev/top mean %.3f'%((g.ev-g.evp).mean(),T(pct(g.ev-g.evp)),100*(g.ev>g.evp).mean(),(g.ev/g.top).mean(),(g.evp/g.top).mean(),o.sq[o.res==2].mean()))
    xa=np.abs(g.x*2.7) if g.x.abs().max()<=1.01 else np.abs(g.x); print('   |x| (share of rim) range %.2f..%.2f'%(g.x.abs().min(),g.x.abs().max()))
    b=np.digitize(g.x.abs(),[.2,.4,.6,.8]); print('   glanced by |x| share of rim (under .2,.4,.6,.8,up): of 100 glanced %s | written median %s | paid median %s | launch |la| median %s'%(T([100*(b==j).mean() for j in range(5)]),T([g.ev[b==j].median() for j in range(5)]),T([g.evp[b==j].median() for j in range(5)]),T([g.la[b==j].abs().median() for j in range(5)])))
    fa=o[o.res==2]; b2=np.digitize(fa.x.abs(),[.2,.4,.6,.8]); print('   fair by |x|: of 100 fair %s | median ev %s'%(T([100*(b2==j).mean() for j in range(5)]),T([fa.ev[b2==j].median() for j in range(5)])))
    ln=of[~gl]; b3=np.digitize(ln.x.abs(),[.2,.4,.6,.8]); print('   lines by |x|: of 100 %s | median ev %s'%(T([100*(b3==j).mean() for j in range(5)]),T([ln.ev[b3==j].median() for j in range(5)])))
    # glanced take MLB's foul ev at the same launch (5-degree steps), rank kept
    E5=np.arange(-85,90,5); rng=np.random.default_rng(5); bm=np.digitize(fr.la.values,E5); bo=np.digitize(of.la.values,E5); new=of.ev.values.copy(); allnew=of.ev.values.copy()
    for j in range(len(E5)+1):
        src=np.sort(fr.ev.values[bm==j]); 
        if len(src)<20: continue
        for mask,arr in ((gl&(bo==j),new),((bo==j),allnew)):
            k=mask.sum()
            if k==0: continue
            r=pd.Series(of.ev.values[mask]).rank(pct=True).values; arr[mask]=np.quantile(src,np.clip(r-0.5/k,0,1))
    print('\n== if glanced balls took MLB fouls\' speeds at the same launch (5-degree steps, rank kept); lines as they are')
    line('ours: glanced -> MLB at launch, + lines',new,GO); line('   of which glanced',new[gl],GO); line('ours: every foul -> MLB at launch',allnew,GO)
    of['new']=new; of['l']=np.digitize(of.la,LE); fr=fr.assign(l=np.digitize(fr.la,LE))
    print('   by launch step: median MLB | ours written | ours paid | ours glanced->MLB + lines | ours lines only (share of the step\'s fouls)')
    for j in range(9):
        x=fr[fr.l==j]; y=of[of.l==j]; print('   %-10s %5.1f | %5.1f | %5.1f | %5.1f | %5.1f (%4.1f)   a game: MLB %.1f ours %.1f ; 95 up a game MLB %.2f, ours written %.2f, paid %.2f, mapped %.2f, lines %.2f'%(LN[j],x.ev.median(),y.ev.median(),y.evp.median(),y.new.median(),y.ev[y.route>=3].median(),100*(y.route>=3).mean(),len(x)/GM,len(y)/GO,(x.ev>=95).sum()/GM,(y.ev>=95).sum()/GO,(y.evp>=95).sum()/GO,(y.new>=95).sum()/GO,(y.ev[y.route>=3]>=95).sum()/GO))
    # all touched
    at=pd.concat([o.ev[o.res==2],pd.Series(new)]); mt=m[(m.res>0)&m.ev.notna()&m.la.notna()]
    print('\nall touched median: MLB %.1f | ours written %.1f | ours with glanced->MLB %.1f ; 10 25 50 75 90: MLB %s ours written %s mapped %s'%(mt.ev.median(),o.ev.median(),at.median(),T(pct(mt.ev)),T(pct(o.ev)),T(pct(at))))
    # squared-up stat the game shows: per contact with fouls
    print('squared-up of 100 contacts (fouls in): MLB %.1f | ours written %.1f | ours glanced->MLB %.1f'%(100*(mt.sq[mt.bs.notna()]>=.8).mean(),100*(o.sq>=.8).mean(),100*(np.r_[o.ev[o.res==2].values/o.top[o.res==2].values,new/of.top.values]>=.8).mean()))
