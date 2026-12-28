# 7b2f6d (579): the ruler tried: the curves themselves (outs of 100, balls stopped of 100) by feet aside on Savant's distance and side; how the error of the cells compares; and where he stands: the spread of feet aside.   python3 -W ignore ruler2.py ARM-3 [YEARS=2026]
from ruler import *
E5=((0,2.5),(2.5,5),(5,7.5),(7.5,10),(10,12.5),(12.5,15),(15,17.5),(17.5,20),(20,25),(25,30))
if __name__=='__main__':
    m=mlb(1); o={n:(lambda d:d[d.way!='Back'])(our(g,1)) for n,g in G_.items()}; jm=mlbplays(); jm=put(jm,[jm.sx+7,jm.sy-6.5,jm.ix+7,jm.iy-6.5],jm.ft,jm.way,1); jm['st']=1.-jm.thru
    k=lambda d:d[(d.ev>=85)&d.pos.isin([4,5,6])]; c=lambda d:f5(np.percentile(k(d).cells-k(d).own,[5,25,50,75,95]),'%+5.1f'); print(YR,'cells less Savant\'s own, feet aside (5 25 50 75 95), 85 up: MLB %s | ours %s'%(c(m),c(o['by direction'])))
    print('feet aside','  '.join('%4.1f'%e[0] for e in E5))
    for p in (5,6,4):
        for s,n in ((1,SG[p][1] if p!=6 else 'middle'),(-1,SG[p][3] if p!=6 else 'hole')):
            if p==4: n='first' if s==1 else 'middle'
            for e in MP:
                cv=lambda d,c,w=None:[(lambda x:100*np.average(x[c],weights=x.w if w else None) if len(x)>=30 else np.nan)(d[(d.pos==p)&(d.ev>=e[0])&(d.ev<e[1])&(s*d.own>=a)&(s*d.own<b)]) for a,b in E5]
                nn=[len(m[(m.pos==p)&(m.ev>=e[0])&(m.ev<e[1])&(s*m.own>=a)&(s*m.own<b)]) for a,b in E5]
                print('%s toward %-6s %d-%d | outs MLB %s | ours %s | nearest %s'%(PN[p],n,*e,s4(cv(m,'out')),s4(cv(o['by direction'],'out')),s4(cv(o['to the nearest'],'out')))); 
                for x in o.values(): x['st']=1.-x.thru
                print('      %27s stops MLB %s | ours %s | nearest %s | plays %s'%('',s4(cv(jm,'st',1)),s4(cv(o['by direction'],'st')),s4(cv(o['to the nearest'],'st')),' '.join(map(str,nn))))
    print('\nwhere the balls are from him: feet aside 10 25 50 75 90, 85 up (minus: toward third)')
    for p in (5,6,4):
        for R in (True,False): f=lambda d:f5(np.percentile(d[(d.pos==p)&(d.ev>=85)&(d.R==R)].own,[10,25,50,75,90]),'%+5.0f'); print('  %s v %s MLB %s | ours %s | nearest %s'%(PN[p],'LR'[R],f(m),f(o['by direction']),f(o['to the nearest'])))
