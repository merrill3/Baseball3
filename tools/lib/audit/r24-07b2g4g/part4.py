# 7b2g4g (752) part 4: exit speed by launch.   python3 -I -B -W ignore part4.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib752 import *
m,o=both(); GM,GO=m[m.res==2].groupby('y').game.nunique().sum(),o.groupby('y').game.nunique().sum(); LN=('under -20','-20 to 0','0 to 10','10 to 18','18 to 25','25 to 32','32 to 40','40 to 50','50 up'); LE=[-20,0,10,18,25,32,40,50]
for q in (m,o): q['l']=np.digitize(q.la,LE)
PC=[10,25,50,75,90]
def stat(q,c,G): v=q[c].values; Y=np.array([[np.percentile(q[c][q.y==y],p) for p in PC] for y in sorted(q.y.unique())]); return len(q)/G,v.mean(),sh(v,q)[1],v.std(),np.percentile(v,PC),Y.std(0,ddof=1)/np.sqrt(len(Y)),100*(v>=95).mean(),sh(100.*(v>=95),q)[1]
print('95 up a game, balls in play (ours without caught foul flies), launch 25, 32, 40, 50 up: MLB',T([((m.res==2)&(m.ev>=95)&(m.la>=x)).sum()/GM for x in (25,32,40,50)],'%.2f'),'| ours',T([((o.route==6)&(o.ev>=95)&(o.la>=x)).sum()/GO for x in (25,32,40,50)],'%.2f'),'| MLB by year at 25 up',T([((m.res==2)&(m.ev>=95)&(m.la>=25)&(m.y==y)).sum()/m.game[(m.res==2)&(m.y==y)].nunique() for y in (2024,2025,2026)],'%.2f'))
print('no exit speed or launch, of 100: MLB fair %.1f, foul %.1f'%tuple(100*m[m.res==j][['ev','la']].isna().any(axis=1).mean() for j in (2,1)))
m=m[m.ev.notna()&m.la.notna()&(m.res>0)]; o=o[o.res>0]; gl=o.route<=2
SETS=(('FAIR',m[m.res==2],o[o.res==2],'ev'),('ALL TOUCHED, glanced as written',m,o,'ev'),('ALL TOUCHED, glanced balls\' losses paid',m,o,'evp'),('FOULS, glanced as written',m[m.res==1],o[o.res==1],'ev'),('FOULS, losses paid',m[m.res==1],o[o.res==1],'evp'),('FOULS, the glanced left out',m[m.res==1],o[(o.res==1)&~gl],'ev'))
for t,a,b,c in SETS:
    print('\n==',t,': a game | mean (error) | SD | 10 25 50 75 90 (error of the median) | 95 up (error)')
    for j in range(-1,9):
        x,y=(a,b) if j<0 else (a[a.l==j],b[b.l==j]); S=[]
        for n,q,k,G in (('MLB',x,'ev',GM),('ours',y,c,GO)): r=stat(q,k,G); S.append(r); print('  %-10s %-4s %5.2f | %5.1f (%.1f) | %4.1f | %s (%.1f) | %4.1f (%.1f)'%('all' if j<0 else LN[j],n,*r[:4],T(r[4]),r[5][2],*r[6:]))
        print('  %15s ours less MLB: mean %+.1f | 10 to 90: %s | 95 up a game %+.2f'%('',S[1][1]-S[0][1],T(S[1][4]-S[0][4],'%+.1f'),(S[1][0]*S[1][6]-S[0][0]*S[0][6])/100))
