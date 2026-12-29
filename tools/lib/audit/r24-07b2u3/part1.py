# 7b2u3 part 1: what each column of Savant's running-game tables counts, by test against Retrosheet's codes, runner by runner. Counts only.   python3 -I -W ignore part1.py > out/part1.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib661 import *; import pickle
M=pickle.load(open('/root/w/M.pkl','rb')); I=pd.read_pickle('/root/w/ids.pkl'); P,C,T=M['P'],M['C'],M['T']
P=P[P.ch!='A'] if 0 else P
for b,q,occs in (('2B',1,(1,)),('3B',2,(2,3))):
    print('\n==== TARGET',b); r='r%d'%q
    a=tab('run',b); s=a.groupby('y')[['n_init','n_sb','n_cs','n_pk','n_bk','n_fb','n_plus','n_minus']].sum()
    for y in Y: print(' Savant',y,s.loc[y].astype(int).to_dict(),'| runners',(a.y==y).sum(),'| tries by rate_sbx x n_init %.0f'%((a.rate_sbx*a.n_init)[a.y==y].sum()))
    p=P[P.occ.isin(occs)]; t=T[(T.base==q)]; c=C[(C.base==q)]
    print(' Retrosheet, a season: chances (plate appearances) with the next base open %.0f, of them with the state asked %.0f; pitches in the state %.0f; pitches with the next base open %.0f'%(len(c)/3,c.occ.isin(occs).sum()/3,len(p)/3,(P.occ.values>>(q-1)&1>0)[(P.occ.values>>q&1)==0].sum()/3))
    ts=t[t.occ.isin(occs)]; k=ts.groupby('code').size()/3; print(' Retrosheet, a season, in the state asked:',k.round(0).to_dict(),'; SB+CS on a pitch %.0f; POCS %.0f; all SB of the base %.0f'%((ts.code.isin(['SB','CS'])&(ts.onpitch==1)).sum()/3,(ts.code=='POCS').sum()/3,(t.code=='SB').sum()/3))
    # runner by runner
    g=pd.DataFrame(dict(id=p[r].map(I),y=p.y)).dropna().groupby(['id','y']).size().rename('pit').reset_index()
    g2=c[c.occ.isin(occs)].assign(id=c.who.map(I)).dropna(subset=['id']).groupby(['id','y']).size().rename('pa').reset_index(); j=a.merge(g,on=['id','y'],how='left').merge(g2,on=['id','y'],how='left').fillna({'pit':0,'pa':0})
    for nm,f in (('SB',ts.code=='SB'),('CS',(ts.code=='CS')),('CSpitch',(ts.code=='CS')&(ts.pick==0)),('POCS',ts.code=='POCS'),('PO',(ts.code=='PO')&(ts.out==1)),('bad',(ts.code=='PO')&(ts.out==0))):
        z=ts[f].assign(id=ts.who.map(I)).dropna(subset=['id']).groupby(['id','y']).size().rename(nm).reset_index(); j=j.merge(z,on=['id','y'],how='left').fillna({nm:0})
    j=j[j.pit>0]; d=j.n_init-j.pit; print(' runner-seasons joined',len(j),'| n_init less pitches: exactly 0 in %.0f of 100, within 2 in %.0f, sum %+d of %d; r %.5f; n_init per plate appearance %.2f'%(100*(d==0).mean(),100*(d.abs()<=2).mean(),d.sum(),j.pit.sum(),np.corrcoef(j.n_init,j.pit)[0,1],j.n_init.sum()/j.pa.sum()))
    for x,y in (('n_sb','SB'),('n_cs','CS'),('n_cs','CSpitch'),('n_pk','PO'),('n_pk','POCS')): print('   %s against %s: sums %d %d, the same for %.1f of 100 runner-seasons, r %.3f'%(x,y,j[x].sum(),j[y].sum(),100*(j[x]==j[y]).mean(),np.corrcoef(j[x],j[y])[0,1]))
    e=j.n_cs+j.n_pk-j.CS-j.POCS-j.PO; print('   n_cs+n_pk against CS+POCS+PO: sums %d %d, same %.1f'%((j.n_cs+j.n_pk).sum(),(j.CS+j.POCS+j.PO).sum(),100*(e==0).mean()))
    x=j.rate_sbx*j.n_init
    for nm,v in (('sb+cs',j.n_sb+j.n_cs),('sb+cs+pk',j.n_sb+j.n_cs+j.n_pk),('plus+minus',j.n_plus+j.n_minus)): print('   rate_sbx x n_init against %s: off by over .5 in %d of %d'%(nm,((x-v).abs()>.5).sum(),len(j)))
    print('   n_plus is sb+bk+fb in %.1f of 100; n_minus is cs+pk in %.1f'%(100*(j.n_plus==j.n_sb+j.n_bk+j.n_fb).mean(),100*(j.n_minus==j.n_cs+j.n_pk).mean()))
    # the splits: does All = Hold + Advance + Out, and the leads the averages over them
    S={m:tab('run',b,m)[['id','y','n_init','n_sb','n_cs','n_pk','n_bk','n_fb','L1','L2','G','T1','T2','TG']] for m in ('Hold','Advance','Out')}; z=a[['id','y','n_init','n_sb','n_cs','n_pk','L1','L2','G','T1','T2','TG']]
    for m,w in S.items(): print('   split %-8s rows %d, sums'%(m,len(w)),w[['n_init','n_sb','n_cs','n_pk','n_bk','n_fb']].sum().astype(int).to_dict(),'| leads (weighted) first %.2f release %.2f; tries columns %.2f %.2f, empty %d'%(*[np.average(w[q][w[q].notna()],weights=w.n_init[w[q].notna()]) if w[q].notna().any() else np.nan for q in ('L1','L2','T1','T2')],w.T1.isna().sum())); z=z.merge(w.add_suffix(m).rename(columns={'id'+m:'id','y'+m:'y'}),on=['id','y'],how='left')
    n=sum(z['n_init'+m].fillna(0) for m in S); print('   All is the three together: same count in %.1f of 100'%(100*(n==z.n_init).mean()))
    for x in ('L1','L2'):
        v=sum(z['n_init'+m].fillna(0)*z[x+m].fillna(0) for m in S)/n; print('   %s of All against the three weighted by n_init: mean gap %.4f, largest %.3f; within .05 ft %.1f of 100'%(x,(z[x]-v).abs().mean(),(z[x]-v).abs().max(),100*((z[x]-v).abs()<.05).mean()))
    q=z[z.T1.notna()]; na,no=q.n_initAdvance.fillna(0),q.n_initOut.fillna(0)
    for x in ('1','2'):
        v=(na*q['L'+x+'Advance'].fillna(0)+no*q['L'+x+'Out'].fillna(0))/(na+no); w=(q['T'+x]-v).abs(); print('   T%s (the tries\' column) against Advance and Out weighted: within .05 ft %.1f of 100, mean gap %.3f; where there are no pk, bk, fb: %.1f of 100 [%d]'%(x,100*(w<.05).mean(),w.mean(),100*(w[(q.n_pk==0)&(q.n_plusX==0)] <.05).mean() if 'n_plusX' in q else 100*(w[(q.n_pk==0)&(q.n_bkAdvance.fillna(0)==0)&(q.n_fbAdvance.fillna(0)==0)]<.05).mean(),((q.n_pk==0)&(q.n_bkAdvance.fillna(0)==0)&(q.n_fbAdvance.fillna(0)==0)).sum()))
    p0=z[(z.n_pk>0)&(z.n_cs==0)&(z.n_sb==0)]; print('   runner-seasons with a man picked off and no try: tries\' lead empty in %d of %d'%(p0.T1.isna().sum(),len(p0)))
c=[(b,y,tab('cat',b,'',y)) for b in ('2B','3B') for y in Y]
for b,y,d in c: print(' catchers',b,y,len(d),'tries',int(d.sb_attempts.sum()),'caught',int(d.n_cs.sum()),'smallest',int(d.sb_attempts.min()))
for b in ('2B','3B'): a=tab('pit',b); print(' pitchers',b,'n_init',a.groupby('y').n_init.sum().to_dict(),'tries',(a.n_sb+a.n_cs).groupby(a.y).sum().to_dict())
print('\n==== WHAT n_init HAS OVER THE PITCHES: throws to the runner\'s base (Retrosheet\'s 1 and 2 in the pitch string)')
W=pd.read_pickle('/root/w/who.pkl'); W['pa']=((W.gid!=W.gid.shift())|(W.inn!=W.inn.shift())|(W.h!=W.h.shift())|(W.bat!=W.bat.shift())|(W.bend.shift()!=-1)).cumsum(); W['old']=W.groupby('pa').pit.shift().fillna(''); W['new']=[p[len(o):] if p.startswith(o) else p for p,o in zip(W.pit,W.old)]
for b,q,occs in (('2B',1,(1,)),('3B',2,(2,3))):
    w=W[W.occ.isin(occs)].assign(id=lambda d:d['w%d'%q].map(I)).dropna(subset=['id']); L=w.new.str.count(r'(?<!\+)'+str(q)); N=w.new.str.count('[ABCFHIKLMOPQRSTVXY]'); g=w.assign(th=L,pi=N).groupby(['id','y'])[['th','pi']].sum().reset_index(); j=tab('run',b).merge(g,on=['id','y']); d=j.n_init-j.pi
    print(' ',b,'n_init %d, pitches %d, throws %d; n_init less pitches %+d, less throws too %+d; the same count: pitches %.1f, with throws %.1f (within 1: %.1f) of 100; slope of the excess on throws %.2f, r %.3f'%(j.n_init.sum(),j.pi.sum(),j.th.sum(),d.sum(),(d-j.th).sum(),100*(d==0).mean(),100*(d==j.th).mean(),100*((d-j.th).abs()<=1).mean(),np.polyfit(j.th,d,1)[0],np.corrcoef(j.th,d)[0,1]))
    t=T[(T.base==q)&T.occ.isin(occs)&(T.out==1)]; t=t.assign(id=t.who.map(I)); f=lambda c:t[t.code.isin(c)].groupby(['id','y']).size().rename('k').reset_index()
    for c in (['CS','PO'],['CS','PO','POCS']): z=tab('run',b).merge(f(c),on=['id','y'],how='left').fillna({'k':0}); print('     n_cs+n_pk against %s put out: %d %d, the same for %.1f of 100, r %.3f'%('+'.join(c),(z.n_cs+z.n_pk).sum(),z.k.sum(),100*(z.n_cs+z.n_pk==z.k).mean(),np.corrcoef(z.n_cs+z.n_pk,z.k)[0,1]))
