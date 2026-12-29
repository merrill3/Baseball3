# The architect's check of 665: MLB's low balls three ways (infield out, infield hit, through) by exit speed and launch. Counts only.
import csv,glob,collections
B=[(0,75,'under 75'),(75,85,'75-85'),(85,95,'85-95'),(95,105,'95-105'),(105,999,'105 up')]
LA=[(-99,-5),(-5,0),(0,3),(3,5),(5,8),(8,10)]
C=collections.defaultdict(lambda:[0,0,0]); L=collections.defaultdict(lambda:[0,0,0]); n=0
for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
    for r in csv.DictReader(open(f,encoding='utf-8-sig')):
        try: la=float(r['launch_angle']); ev=float(r['launch_speed']); loc=int(float(r['hit_location']))
        except: continue
        if la>=10 or 'bunt' in (r.get('des') or '').lower() or r.get('home_team')=='COL': continue
        e=r.get('events') or ''
        k=2 if loc>=7 else (1 if e in ('single','double','triple') else 0)
        n+=1
        for a,b,nm in B:
            if a<=ev<b: C[nm][k]+=1
        for a,b in LA:
            if a<=la<b: L[(a,b)][k]+=1
print('low balls',n)
print('by exit speed: balls of 100; of 100 in the band: infield out or other, infield hit, through; infield hits of 1,000 low balls')
for a,b,nm in B:
    c=C[nm]; t=sum(c); print('  %-8s %5.1f | %5.1f %5.1f %5.1f | %5.1f'%(nm,100*t/n,100*c[0]/t,100*c[1]/t,100*c[2]/t,1000*c[1]/n))
print('  all: infield hits %.1f of 1,000; through %.1f'%(1000*sum(C[x][1] for x in C)/n,1000*sum(C[x][2] for x in C)/n))
print('by launch: balls of 100; through of 100; infield hits of 100')
for a,b in LA:
    c=L[(a,b)]; t=sum(c); print('  %4d to %3d  %5.1f | %5.1f | %5.1f'%(a,b,100*t/n,100*c[2]/t,100*c[1]/t))
