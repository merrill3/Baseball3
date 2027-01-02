import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v749/ours'); from mlb import *
if __name__=='__main__':
    b,f,lab=get(); b['b']=np.where(b.dep.notna(),np.digitize(b.dep.fillna(0),CUT),-1); f['b']=np.where(f.dep.notna(),np.digitize(f.dep.fillna(0),CUT),-1)
    print('bip with depth lacking a direction (hc): %.4f'%(1-b.hasp[b.b>=0].mean()))
    def share(bb,ff,nm,err=True):
        out=[]
        for j in range(6):
            who=np.concatenate([bb.who[bb.b==j].values,ff.who[ff.b==j].values]); num=np.concatenate([np.zeros((bb.b==j).sum()),np.ones((ff.b==j).sum())]); out.append(boot(num,np.ones(len(num)),who) if err else (100*num.mean(),0))
        print(' %-44s'%nm,' '.join('%.1f (%.1f)'%x for x in out)); return np.array([x[0] for x in out])
    r0=share(b[b.hasp],f,"report's definition (bip with depth and direction; fouls with depth)")
    r1=share(b,f,'bip with depth, direction or not')
    share(b[b.hasp],f[f.ev.notna()&f.la.notna()],'fouls need ev and la too (tracked row)')
    for yy in (2024,2025,2026): share(b[b.y==yy],f[f.y==yy],'year %d'%yy,False)
    # missing depth by kind of contact
    LB=[-91,-30,-10,0,10,25,40,55,91]; EB=[0,60,75,85,95,200]
    for nm,q in (('bip',b),('foul',f)):
        k=q[q.ev.notna()&q.la.notna()]; la=np.digitize(k.la,LB[1:-1]); ev=np.digitize(k.ev,EB[1:-1]); mis=(k.b<0).values
        print(nm,'depth missing, of 100, by launch class (<-30,-30..-10,-10..0,0..10,10..25,25..40,40..55,55+):',[ '%.1f'%(100*mis[la==i].mean()) for i in range(8)])
        print(nm,'depth missing, of 100, by ev class (<60,60-75,75-85,85-95,95+):',[ '%.1f'%(100*mis[ev==i].mean()) for i in range(5)], 'n missing',int(mis.sum()))
        if nm=='foul':
            k2=q[q.b>=0]; noev=k2.ev.isna().values; print(' fouls with depth: no ev, of 100, by band:',[ '%.1f'%(100*noev[k2.b.values==j].mean()) for j in range(6)], '| by side out/mid/in',[ '%.1f'%(100*noev[np.digitize(k2.ins.fillna(0),SC)==s].mean()) for s in range(3)])
    # impute bands of missing-depth balls by (la class, ev class, side)
    def impute(q):
        k=q[q.ev.notna()&q.la.notna()&q.ins.notna()]; c=np.digitize(k.la,LB[1:-1])*15+np.digitize(k.ev,EB[1:-1])*3+np.digitize(k.ins,SC); have=k.b.values>=0
        tab=np.zeros((120,6)); np.add.at(tab,(c[have],k.b.values[have]),1); p=tab/np.maximum(tab.sum(1,keepdims=True),1); add=np.zeros(6)
        for cc in np.unique(c[~have]): add+=p[cc]*(c[~have]==cc).sum()
        return add,(~have).sum()
    ab,nb=impute(b); af,nf=impute(f); nb6=np.array([(b.b==j).sum() for j in range(6)]); nf6=np.array([(f.b==j).sum() for j in range(6)])
    # fouls lacking both: spread like fouls with depth but no ev
    both=(f.b<0)&(f.ev.isna()|f.la.isna()); k=f[(f.b>=0)&f.ev.isna()]; pb=np.array([(k.b==j).mean() for j in range(6)]); af2=af+pb*both.sum()
    print('missing-depth balls put back by their launch, speed and side: bip +%d (%s), fouls +%d with ev (%s) and +%d with nothing'%(nb,ab.round(0),nf,af.round(0),both.sum()))
    r2=100*(nf6+af2)/(nf6+af2+nb6+ab); print(' foul share, all balls with missing depth put back:',r2.round(1),' change vs bip-with-depth row:',(r2-r1).round(2),' vs report row',(r2-r0).round(2))
    # extreme bound: every missing-depth foul into band j, no missing bip there; and the reverse
    mf=(f.b<0).sum(); mb=(b.b<0).sum(); hi=100*(nf6+mf)/(nf6+mf+nb6); lo=100*nf6/(nf6+nb6+mb); print(' extreme bounds (all missing fouls, or all missing bip, in one band):',lo.round(1),'to',hi.round(1))
    print('overall foul share: all balls %.2f ; with depth %.2f'%(100*len(f)/(len(f)+len(b)),100*(f.b>=0).sum()/((f.b>=0).sum()+(b.b>=0).sum())))
