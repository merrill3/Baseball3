# The architect's check of 673: MLB's "a foot farther at the catch" by year, from Savant's catcher-throwing tables
# (kept outside the repository). Catcher-seasons of 15 tries or more; men caught of 100 on pop time, distance, speed.
#   python3 -I foot673.py DIR   (DIR holds cat-2024.csv, cat-2025.csv). Counts only.
import csv, sys, numpy as np
for y in ('2024','2025'):
    X=[];Y=[];W=[]
    for r in csv.DictReader(open('%s/cat-%s.csv'%(sys.argv[1],y),encoding='utf-8-sig')):
        try:
            n=float(r['sb_attempts'])
            if n<15: continue
            X.append([1,float(r['pop_time']),float(r['runner_distance_from_second']),float(r['seasonal_runner_speed'])]); Y.append(100*float(r['n_cs'])/n); W.append(n)
        except Exception: pass
    X=np.array(X);Y=np.array(Y);sw=np.sqrt(np.array(W)); b=np.linalg.lstsq(X*sw[:,None],Y*sw,rcond=None)[0]
    print(y,len(Y),'catcher-seasons; a tenth',round(-b[1]/10,2),'; a foot',round(b[2],2))
