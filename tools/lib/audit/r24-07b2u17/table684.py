# 7b2u17: 682's table with e4, e4h: "off" in errors (both sides'); e4h less e4 and how much farther from MLB it is, over the difference's own error (the brief's rule b: 2.6).   python3 table684.py > out/table.txt
import re,os; H=os.path.dirname(os.path.abspath(__file__)); O=H+'/../r24-07b2u16/out/'; F={'e2':H+'/../r24-07b2u15/out/e2-read.txt','e3':O+'e3-read.txt','e3h':O+'e3h-read.txt','e4':H+'/out/e4-read.txt','e4h':H+'/out/e4h-read.txt'}; X={}; order=[]
R=re.compile(r'^  (\S.*?)\s+MLB\s+(-?[\d.]+) \(([\d.]+)\) \| \S+\s+(-?[\d.]+) \(([\d.]+)\)'); FIT={'habit':'F F','tries against, left over right':'F F','gain on tries, left':'- F'}
for a,f in F.items():
    sec=''
    for l in open(f):
        if re.match(r'^(THE|TRIES|BY|WHERE|RUNS|====|  the same, ours scaled)',l): sec=l[:34].strip()
        m=R.match(l)
        if m and 'the same' not in sec:
            k=(sec if '====' not in sec else 'NEW ROWS',m[1]); X.setdefault(k,{})[a]=[float(x) for x in m.groups()[1:]]; k in order or order.append(k)
s0=None
for k in order:
    if k[0]!=s0: print(k[0]); s0=k[0]
    d=X[k]; M,E=d['e2'][:2]; off=lambda a:(d[a][2]-M)/max((E*E+d[a][3]**2)**.5,1e-9); g=d['e4h'][2]-d['e4'][2]; ge=(d['e4h'][3]**2+d['e4'][3]**2)**.5; far=(abs(d['e4h'][2]-M)-abs(d['e4'][2]-M))/max(ge,1e-9)
    print('  %-40s %6.2f (%.2f) | %s | less %+6.2f (%.2f) farther %+.1f%s'%(k[1],M,E,' '.join('%6.2f %+5.1f'%(d[a][2],off(a)) for a in F),g,ge,far,(' fitted '+FIT[k[1]] if k[1] in FIT and '22' in k[0] else '')))
