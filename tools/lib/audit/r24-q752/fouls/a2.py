import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/fouls'); from vlib import *
def own(q,unit):
    b=q[(q.bs>=50)]; g=b.groupby(unit).bs; mu=g.mean(); n=g.size(); d=q.bs-q[unit].map(mu); d[(q[unit].map(n).fillna(0)<50)|(q.bs<50)]=np.nan; return d
def err(q,fn,mlb_):
    return boot_m(q,fn,40) if mlb_ else seas(q,fn)
if __name__=='__main__':
    m=mlb(); oa=ours(False); m['unit']=m.who*2+m.R; m['dbs']=own(m,'unit'); oa['dbs']=own(oa,'unit'); o=oa[oa.res>0].copy()
    mt=m[(m.res>0)&m.bs.notna()&m.dep.notna()&m.mph.notna()].copy()
    for q in (mt,o): q['k']=np.round(q.dbs/3).clip(-3,3); q['fam']=np.where(q.ev.isna()|q.la.isna(),-1,(q.sq>=.8)*2+((q.la>=-20)&(q.la<=50))*1)  # 3: squared & normal launch; 2: squared, launch out; 1: soft normal launch; 0 soft launch out
    KN=('fastballs','breaking','off-speed')
    def famrow(q,mlb_):
        f=q[(q.res==1)&(q.fam>=0)]
        fn=lambda x: np.array([100*(x.fam==j).mean() for j in (3,2,1,0)])
        return fn(f),err(f,fn,mlb_),len(f)
    print('== FAMILIES, of 100 fouls with a reading: [squared>=.8 & launch -20..50 | squared & launch outside | under .8 & launch inside | under .8 & outside]  (errors)')
    for lab,q,mlb_ in (('MLB',mt,1),('ours all',o,0),('ours glanced',o[(o.res!=1)|(o.route<=2)],0),('ours lines',o[(o.res!=1)|(o.route>=3)],0)):
        v,e,n=famrow(q,mlb_); print('  %-13s all        n %6d: %s (%s)'%(lab,n,T(v),T(e,'%.1f')))
        for j in range(3): v,e,n=famrow(q[q.kind==j],mlb_); print('  %-13s %-10s n %6d: %s (%s)'%(lab,KN[j],n,T(v),T(e,'%.1f')))
        for k in (-2,-1,0,1,2): v,e,n=famrow(q[q.k==k],mlb_); print('  %-13s bat %+d mph n %6d: %s (%s)'%(lab,3*k,n,T(v),T(e,'%.1f')))
    print('\n== PER 100 TOUCHED (tracked) by bat speed over own mean (3 mph steps -9..+9): fair | foul squared>=.8 | foul under .8 | foul no reading ; then fair squared share')
    for lab,q,mlb_ in (('MLB',mt,1),('ours',o,0)):
        for k in range(-3,4):
            x=q[q.k==k]; fn=lambda x: np.array([100*(x.res==2).mean(),100*((x.res==1)&(x.fam>=2)).mean(),100*((x.res==1)&(x.fam>=0)&(x.fam<2)).mean(),100*((x.res==1)&(x.fam<0)).mean(),100*(x.sq[(x.res==2)&x.sq.notna()]>=.8).mean()])
            print('  %-5s %+d n %6d: %s (%s)'%(lab,3*k,len(x),T(fn(x)),T(err(x,fn,mlb_),'%.1f')))
    print('   ours split of foul squared: glanced / lines, and foul under .8: glanced / lines')
    for k in range(-3,4):
        x=o[o.k==k]; g=x.route<=2; f=x.res==1
        print('  ours  %+d: sq glanced %.1f lines %.1f | soft glanced %.1f lines %.1f'%(3*k,100*(f&g&(x.fam>=2)).mean(),100*(f&~g&(x.fam>=2)).mean(),100*(f&g&(x.fam<2)).mean(),100*(f&~g&(x.fam<2)).mean()))
    # by bat direction: foul share and squared share among fouls
    print('\n== BY BAT DIRECTION (10 deg steps, + pull): foul of 100 touched | of fouls with reading: squared>=.8 | foul ev 10 25 50 75 90 ; fair squared share')
    E=[-30,-20,-10,0,10,20,30]
    for lab,q in (('MLB',mt),('ours',o),('ours glanced only',o[(o.res!=1)|(o.route<=2)]),('ours lines only',o[(o.res!=1)|(o.route>=3)])):
        b=np.digitize(q.ad,E)
        for j in range(8):
            x=q[b==j]; f=x[(x.res==1)&(x.fam>=0)]
            print('  %-17s %9s n %6d: foul %5.1f | squared %5.1f | %s | fair sq %5.1f'%(lab,('under -30','-30..-20','-20..-10','-10..0','0..10','10..20','20..30','30 up')[j],len(x),100*(x.res==1).mean(),100*(f.fam>=2).mean(),T(pct(f.ev)),100*(x.sq[(x.res==2)]>=.8).mean()))
