# 7b2u: the size of a habit, year by year (its error), MLB and ours; ours with Baserunning's jump put in; outs of ours by who tries most.   python3 -I -W ignore habit.py > out/habit.txt
import io,contextlib,numpy as np,pandas as pd,pickle
src=open(__file__.replace('habit.py','runner.py')).read().split('B={}')[0]; exec(src)
for base in (1,2):
    for n,D,S in (('MLB',M,(2024,2025,2026)),('ours',O,(651,652,653,654))):
        d=D['C'][(D['C'].base==base)&D['C'].v.notna()].reset_index(drop=True); y=d.tr.values.astype(float); g=(d.who.astype(str)+'/'+d.y.astype(str)).values; e=X(d,d.v,1); r=[]
        def h(A): 
            eta=A@fit(A,y); return [ml(eta[(d.y==s).values],y[(d.y==s).values],g[(d.y==s).values])[1] for s in S]
        q=h(e); print('base %d %-4s habit beyond states and speed, log odds, by season %s: %.2f (%.2f)'%(base,n,' '.join('%.2f'%x for x in q),np.mean(q),np.std(q,ddof=1)/len(q)**.5))
        if n=='ours':
            j=(d.jump-.12).values*10; A=np.column_stack([e,j,np.maximum(j,0),j*(d.v-27.5)]); q=h(A); b=fit(A,y); print('   with the jump in (%.2f log odds for .1 s quicker, below the middle), left: %s: %.2f; jump\'s sd between runners .%03d s'%(-b[-3],' '.join('%.2f'%x for x in q),np.mean(q),1000*d.groupby('who').jump.first().std()))
            T=D['T'][D['T'].base==base]; t=T.merge(d[['who','y','jump']].drop_duplicates(['who','y']),on=['who','y']); z=pd.qcut(t.jump,3,labels=False); print('   out of 100 of our tries by jump, quick to slow:',' '.join('%.1f'%(100*x) for x in t.out.groupby(z).mean()))
