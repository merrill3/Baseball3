# 7b2r6: last raw counts for the report.   python3 -W ignore counts.py > out/counts.txt
from faults import *
M=mlbfly(True); O=pd.concat([ourfly(*q) for q in Q],ignore_index=True); er=lambda x:100*(x.mean()*(1-x.mean())/max(1,len(x)))**.5
def line(n,f):
    s=[]
    for d in (M[M.y==2024],M[M.y==2025],M[M.y==2026],M,O): x=d[f(d)]; t=x[x.tried>0]; s.append('%.1f (%.1f), %.1f (%.1f)'%(100*x.tried.mean(),er(x.tried),100*t.out.mean(),er(t.out)))
    a,b=M[f(M)],O[f(O)]; print('%-26s '%n+' | '.join(s)+' | %.0f plays a season'%(len(a)/3*abs(a.tried.mean()-b.tried.mean())))
print('tries of 100 (error), outs of 100 tries (error): 2024 | 2025 | 2026 | all | ours, 16 seasons | apart')
line('third, all',lambda d:d.to==3); line('third, one out',lambda d:(d.to==3)&(d.outs==1)); line('third, ahead 3+',lambda d:(d.to==3)&(d['diff']>=3)); line('third, else',lambda d:(d.to==3)&(d['diff']<3)); line('home, across',lambda d:(d.to==4)&d.ang.between(60,90)); line('home, under 27',lambda d:(d.to==4)&(d.v<27)); line('home, 28.3 up',lambda d:(d.to==4)&(d.v>=28.3))
