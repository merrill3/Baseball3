# MLB's own double-play grounders: what MLB made of them beside a toss (tossdp.js).   SCR=.. python3 dpread.py BALLS NAME=TOSS.f32 ..
import sys,os,numpy as np,pandas as pd; B=sys.argv[1]; b=pd.read_pickle(B+'.pkl').reset_index(drop=True); e=b.events.fillna('')
KEY=['ev','spray','vb','vr','who','L','on','outs']; m=pd.DataFrame(dict(ev=b.launch_speed,spray=b.spray,vb=b.vb,vr=b.vr,who=b.hit_location.fillna(9),L=(b.stand=='L')*1,on=1+2*b.on_2b.notna()+4*b.on_3b.notna(),outs=b.outs_when_up)); m['k']=np.select([e.eq('grounded_into_double_play'),e.isin(['force_out','fielders_choice','fielders_choice_out','double_play']),e.isin(['single','double','triple']),e.str.contains('error')],['DP','FC','hit','E'],'out')
C='i foul code who T0 ready t2 cov2 r2 t1 tb base rel ran d2 cpos cway mar on outs ro z'.split(); Z=[('MLB',m)]; T={}
for a in sys.argv[2:]:
    n,f=a.split('='); t=pd.DataFrame(np.fromfile(f,'<f4').reshape(-1,22),columns=C).drop_duplicates('i').set_index('i').reindex(range(len(b))); q=m.copy(); q['who']=t.who+1; q['k']=t.code.map({1:'out',5:'DP',6:'FC',7:'E',8:'hit',9:'hit',10:'hit'}).fillna('out'); ok=t.foul==0; Z.append((n,q[ok])); T[n]=t[ok]
S=lambda k,w:100*k.eq(w).mean()
for n,d in Z: k=d.k; print('%-9s DP %.1f force only %.1f batter only %.1f hits %.1f errors %.1f | tried at second %.1f of %.1f fielded, both out of those %.1f %%'%(n,S(k,'DP'),S(k,'FC'),S(k,'out'),S(k,'hit'),S(k,'E'),S(k,'DP')+S(k,'FC'),S(k,'DP')+S(k,'FC')+S(k,'out'),100*S(k,'DP')/(S(k,'DP')+S(k,'FC'))))
def cut(t,c,E):
    print('by',t,E); 
    for n,d in Z:
        g=d.groupby(pd.cut(d[c],E,right=False),observed=False).k; f=lambda h:' '.join('%5.1f'%h(k) for _,k in g); tr=lambda k:k.isin(['DP','FC']); print('  %-9s DP'%n,f(lambda k:S(k,'DP')),'| tried, of outs',f(lambda k:100*tr(k).sum()/max(1,k.isin(['DP','FC','out']).sum())),'| both out of those',f(lambda k:100*k.eq('DP').sum()/max(1,tr(k).sum())),'| hits',f(lambda k:S(k,'hit')),('| n '+' '.join('%d'%len(k) for _,k in g)) if n=='MLB' else '')
cut('exit speed','ev',[0,60,70,80,90,95,100,105,130]); cut('direction','spray',[-46,-36,-27,-18,-9,0,9,18,27,36,46]); cut('batter speed','vb',[20,25.5,26.5,27.3,28,29,32]); cut('runner speed','vr',[20,25.5,26.5,27.3,28,29,32]); cut('who P C 1B 2B 3B SS','who',[1,2,3,4,5,6,7]); cut('side R L','L',[0,1,2]); cut('bases 1 12 13 123','on',[1,3,5,7,8]); cut('outs','outs',[0,1,2])
for n,t in T.items():
    print(n,'medians by who: got it, ready after, ball at second, cover there, runner there, spare; relay less batter');
    for w in range(6): q=t[(t.who==w)&(t.T0>0)&(t.r2>0)]; r=q[q.rel>0]; print('  ',['P','C','1B','2B','3B','SS'][w],len(q),' '.join('%.2f'%v for v in(q.T0.median(),(q.ready-q['T0']).median(),q.t2.median(),q.cov2.median(),q.r2.median(),(q.r2-q.t2).median(),(r.rel-r.tb).median(),(r.rel-r.t2).median())),'| waits for the cover %.0f %%'%(100*(q.cov2>=q.t2-1e-4).mean()),'| feet to second %.0f'%q.d2.median())
