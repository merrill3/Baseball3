# hits of 100 had past MLB's 90th / 75-90 / under the 10th, the nine cells pooled on MLB's counts, off other50's own tables
import re,sys
H=sys.argv[0].rsplit('/',1)[0]
for b in ('under 10th','75-90','over 90th'):
    o=[]
    for a in ('k50','k75','k150'):
        R=[re.search(r'MLB ([\d.]+) \([\d.]+\) n (\d+) \| today ([\d.]+) \S+ \| arm ([\d.]+)',l).groups() for l in open(H+'/out/other50_54%s.txt'%a) if 'hits of had,' in l and ', '+b in l]; assert len(R)==9
        w=[float(r[1]) for r in R]; f=lambda i:sum(float(r[i])*x for r,x in zip(R,w))/sum(w)
        if a=='k50': o+=['MLB %.1f'%f(0),'t16f %.1f'%f(2)]
        o.append('%s %.1f'%(a,f(3)))
    print(b,'|',' | '.join(o))
