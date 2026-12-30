# 7b2u9 part 1: MLB's judged rows by year, and which error is the larger. Counts only.   python3 -W ignore mlb671.py > out/mlb671.txt ; writes out/mlb671.json (null671.py and rule670.json's maker read it)
from rows671 import *; from concurrent.futures import ProcessPoolExecutor as Pool
OLD={JUDGED[0]:(2.26,.11),JUDGED[1]:(.53,.02),JUDGED[2]:(-4.,.9),JUDGED[3]:(.38,.06),JUDGED[4]:(10.89,.05),JUDGED[5]:(10.89,.09),JUDGED[6]:(.78,.03),'a foot farther at the catch':(3.22,.76),'distance at the catch, mean':(56.06,.2),'  distance by catcher 10':(55.05,.2),'  distance by catcher 50':(56.11,.2),'  distance by catcher 90':(57.30,.2),JUDGED[17]:(5.6,.9),'tries 50':(1.38,.1),'tries 90':(4.93,.23),'habit':(.67,.03),'share':(16.57,3.58),**{'caught, catchers fifth %d'%(i+1):v for i,v in enumerate([(28.18,1.38),(24.17,1.33),(20.98,1.23),(17.4,1.18),(16.58,1.12)])}}
SETS={'all':(2024,2025,2026),'2024':(2024,),'2025':(2025,),'2026':(2026,),'-2024':(2025,2026),'-2025':(2024,2026),'-2026':(2024,2025)}
def one(a):
    M,s=a; N=redraw(M,np.random.default_rng(s)); o={}
    for k,ys in SETS.items():
        try: o[k]={n:v[0] for n,v in mlb(N,ys).items()}
        except Exception as e: o[k]={}
    return o
if __name__=='__main__':
    M=mtabs(); V={k:mlb(M,ys) for k,ys in SETS.items()}; NB=int(os.environ.get('NB',120))
    with Pool(4) as p: B=list(p.map(one,[(M,s) for s in range(NB)]))
    out={}
    for n in JUDGED+FIT+['held']:
        if n not in V['all']: continue
        q={}
        for k in SETS: b=np.array([x[k].get(n,np.nan) for x in B],float); v,f=V[k].get(n,(np.nan,0)); q[k]=[float(v),float(f or np.nanstd(b)),float(np.nanstd(b))]
        out[n]=q
    json.dump(out,open(H+'/out/mlb671.json','w'),indent=0); c=mtabs()['c']; print('catcher-seasons with every number, by year: %s; pitcher-seasons on the ruler (162 pitches, 5 tries): %s'%(c.groupby('y').size().to_dict(),ruler(M['p']).groupby('y').size().to_dict()))
    print('%-46s| 670 (error)    | all years (sampling) |  2024   2025   2026 (sampling)            | sd of the years | the larger'%'row'); nb=0
    for n,q in out.items():
        y=[q[k][0] for k in ('2024','2025','2026')]; y=[v for v in y if v==v]; sd=np.std(y,ddof=1); s=q['all'][1]; nb+=(sd>s)*(n in JUDGED); o=OLD.get(n)
        if n==FIT[0]: print('-- fitted or read, not judged'); 
        print('%-46s| %-14s | %7.2f (%.2f)       | %s | %.2f  | %.2f %s'%(n.strip(),'%.2f (%.2f)'%o if o else '',q['all'][0],s,' '.join('%.2f (%.2f)'%(q[k][0],q[k][1]) for k in ('2024','2025','2026')),sd,max(s,sd),'YEARS' if sd>s else 'sampling'))
    print('the years\' spread is the larger on %d of %d judged rows'%(nb,len(JUDGED)))
