import pandas as pd,numpy as np,sys
d=pd.read_pickle(sys.argv[1]); d=d[d.ad.notna()&d.aa.notna()&d.la.notna()]; d['u']=d.la-d.aa; F=np.arange(-48,49,4)
for a,b in ((-45,-20),(-20,-5),(-5,8),(8,20),(20,35)):
    q=d[(d.u>=a)&(d.u<b)]; print('turn',a,b,'share of ALL touched by direction (4-deg cells, from',F[0],'), then foul'); 
    for lo in range(-30,31,5):
        w=q[q.ad.between(lo,lo+5,inclusive='left')]; h=np.histogram(w.p[w.fair],F)[0]/len(w)*100; print('%4d'%lo,' '.join('%4.1f'%x for x in h),'| %4.0f'%(100*(~w.fair).mean()),len(w))
