# whocontact.py's thirds for a played season's recorded swings (rec.js), and for MLB sorted a season at a time as ours are (MLB; MLB3: all three years together, whocontact.py's own): the best less the worst third at the same timing.   ourthirds.py REC,REC.. ..
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.abspath(__file__))+"/../r24-04b10d"]; from paper import *
for x in sys.argv[1:]:
    D=read(*x.split(',')) if x[:3]!='MLB' else pd.read_pickle('/root/w/mlbsw.pkl')
    if x[:3]=='MLB': D['id']=D.bat.astype(int)*(1 if x=='MLB3' else 10)+(0 if x=='MLB3' else D.y-2023); D['miss']=D.miss.astype(float)
    D['h']=(D.game%2).astype(int); D['e']=D.miss-(D.miss.groupby(D.c).transform('mean')); r=D.groupby(['id','h']).e.agg(['mean','size']); r=r[r['size']>=300]['mean']; v=r.reindex(pd.MultiIndex.from_arrays([D.id,1-D.h])).values; q=np.nanquantile(v,[0,1/3,2/3,1]); e=[-91,-30,-20,-10,0,10,20,30,91]; print('=====',x,'hitter halves',len(r))
    for g in range(3):
        m0=(D.g==g).values&np.isfinite(v); ref=np.bincount(D.c.values[m0],minlength=400).astype(float); P=[]
        for l,u in zip(q,q[1:]):
            d=D[m0&(v>=l)&(v<=u)]; n=np.bincount(d.c.values,minlength=400); w=np.where(n>=5,ref/np.maximum(n,1),0)[d.c.values]; b=np.clip(np.digitize(d.ad.values,e)-1,0,7); H=np.bincount(b,w,8); R=np.bincount(b,w*d.miss.values,8)/np.maximum(H,1); P.append((H/H.sum(),R))
        (a,A_),(c,C)=P[0],P[2]; print(GN[g],'all %.1f, timing %.1f, at the same timing %.1f (MLB %s) |'%(100*((c*C).sum()-(a*A_).sum()),100*(((c-a)*(A_+C)/2).sum()),100*((a+c)/2*(C-A_)).sum(),(9.6,11.2,13.5)[g]),'missed by direction, best',' '.join('%.0f'%(100*x) for x in A_),'worst',' '.join('%.0f'%(100*x) for x in C))
