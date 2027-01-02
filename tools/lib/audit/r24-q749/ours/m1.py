import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v749/ours'); from mlb import *
if __name__=='__main__':
    b,f,lab=get()
    known=['foul','foul_tip','foul_bunt','bunt_foul_tip','foul_pitchout']; print('foul download labels (all parks):',{k:int(lab.get(k,0)) for k in known},'other labels total',int(lab.sum()-sum(lab.get(k,0) for k in known)))
    ft=f[f.lab=='foul_tip']; f=f[f.lab=='foul']
    print('Colorado out: bip',len(b),'fouls',len(f),'foul tips',len(ft))
    for nm,q in (('bip',b),('foul',f),('foul_tip',ft)):
        if len(q)==0: continue
        tr=q.bs.notna()&q.aa.notna()&q.ad.notna()&q.dep.notna()
        print(' %-8s has ev %.3f la %.3f dep %.3f bat-tracked(all 4) %.3f | dep&ev&la %.3f | ev&la but no dep %.4f | dep but no ev %.4f | neither %.4f'%(nm,q.ev.notna().mean(),q.la.notna().mean(),q.dep.notna().mean(),tr.mean(),(q.dep.notna()&q.ev.notna()&q.la.notna()).mean(),(q.ev.notna()&q.la.notna()&q.dep.isna()).mean(),(q.dep.notna()&q.ev.isna()).mean(),(q.dep.isna()&q.ev.isna()).mean()))
        print('     dep missing by year',[ '%d: %.3f'%(yy,g.dep.isna().mean()) for yy,g in q.groupby('y')])
    # C1: fouls with ev, la, dep
    t=f[f.ev.notna()&f.la.notna()&f.dep.notna()&f.ins.notna()].copy(); t['b']=np.digitize(t.dep,CUT); t['s']=np.digitize(t.ins,SC); t['h']=(t.ev>=95)*1.; LB=[-91,-10,10,25,40,91]
    print('\nMLB fouls with ev, la, depth:',len(t),' hard share all %.1f (%.1f)'%boot(t.h.values,np.ones(len(t)),t.who.values))
    def row(nm,q):
        h=q[q.h==1]; c=np.histogram(h.la,LB)[0]; a=np.histogram(q.la,LB)[0]
        mid=boot(((q.h==1)&(q.la>=10)&(q.la<40)).values*1.,np.ones(len(q)),q.who.values); hi=boot(((q.h==1)&(q.la>=25)).values*1.,np.ones(len(q)),q.who.values); hs=boot(q.h.values,np.ones(len(q)),q.who.values)
        print(' %-8s n %6d hard %.1f (%.1f) | hard fouls la 10/50/90 %s | la classes of hard (<-10,-10..10,10..25,25..40,40+) %s | of ALL fouls: hard & la 10..40: %.2f (%.2f); hard & la>=25: %.2f (%.2f) | all fouls la 10/50/90 %s classes %s'%(nm,len(q),hs[0],hs[1],np.percentile(h.la,[10,50,90]).round(0),(100*c/c.sum()).round(1),mid[0],mid[1],hi[0],hi[1],np.percentile(q.la,[10,50,90]).round(0),(100*a/a.sum()).round(1)))
    row('all',t)
    for j in range(6): row('band %d'%(j+1),t[t.b==j])
    for s,nm in ((2,'inside'),(1,'middle'),(0,'outside')): row(nm,t[t.s==s])
    # joint grid: share of all fouls by ev class x la class
    EB=[0,70,85,95,105,130]; g=np.histogram2d(t.ev,t.la,[EB,LB])[0]; print('\nMLB fouls joint, of 100 fouls: rows ev <70,70-85,85-95,95-105,105+; cols la classes'); print((100*g/g.sum()).round(2))
    for j in (1,2,3): q=t[t.b==j]; g=np.histogram2d(q.ev,q.la,[EB,LB])[0]; print('band',j+1); print((100*g/g.sum()).round(2))
