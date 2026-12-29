# The architect's check of 663: men caught of 100 tries of second for a tenth of a second of the catcher's time, between catchers (Savant's catcher-throwing page). Counts only.
import csv,sys,math
for y in ('2024','2025'):
    R=[]
    for r in csv.DictReader(open('sv3/cat-%s.csv'%y,encoding='utf-8-sig')):
        try: n=float(r['sb_attempts']); cs=float(r['n_cs']); pop=float(r['pop_time'])
        except: continue
        if n>=15: R.append((n,cs,pop))
    N=sum(a for a,_,_ in R); mp=sum(a*p for a,_,p in R)/N; mc=sum(c for _,c,_ in R)/N
    sxx=sum(a*(p-mp)**2 for a,_,p in R); sxy=sum(a*(p-mp)*(c/a-mc) for a,c,p in R); b=sxy/sxx
    res=sum(a*((c/a-mc)-b*(p-mp))**2 for a,c,p in R)/(len(R)-2); se=math.sqrt(res/sxx)
    ps=sorted(p for _,_,p in R); q=lambda f: ps[int(f*(len(ps)-1))]
    print('%s: catchers %d, tries %d, caught %.1f of 100; a tenth of a second slower: %.1f points (%.1f); time 10th 50th 90th %.3f %.3f %.3f'%(y,len(R),N,100*mc,10*b,10*se,q(.1),q(.5),q(.9)))
