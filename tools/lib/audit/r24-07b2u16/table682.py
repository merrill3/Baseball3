# 7b2u16: the reads side by side: MLB, e2, e3, e3h; "off" in errors (both sides'); e3h less e3, in its own error (the two arms') and as |off| worse or better.   python3 table682.py > out/table.txt
import re,os; H=os.path.dirname(os.path.abspath(__file__)); F={'e2':H+'/../r24-07b2u15/out/e2-read.txt','e3':H+'/out/e3-read.txt','e3h':H+'/out/e3h-read.txt'}; X={}; order=[]
R=re.compile(r'^  (\S.*?)\s+MLB\s+(-?[\d.]+) \(([\d.]+)\) \| \S+\s+(-?[\d.]+) \(([\d.]+)\)'); FIT={'habit','tries against, left over right'}
for a,f in F.items():
    sec=''; 
    for l in open(f):
        if re.match(r'^(THE|TRIES|BY|WHERE|RUNS|====|  the same, ours scaled)',l): sec=l[:34].strip()
        m=R.match(l)
        if m and 'the same' not in sec and '==' not in sec[:0]:
            k=(sec if '====' not in sec else 'NEW ROWS',m[1]); X.setdefault(k,{})[a]=[float(x) for x in m.groups()[1:]]; k in order or order.append(k)
s0=None; W={}
for k in order:
    if k[0]!=s0: print(k[0]); s0=k[0]
    d=X[k]; M,E=d['e2'][:2]; off=lambda a:(d[a][2]-M)/max((E*E+d[a][3]**2)**.5,1e-9); g=d['e3h'][2]-d['e3'][2]; ge=(d['e3h'][3]**2+d['e3'][3]**2)**.5; wo=abs(off('e3h'))-abs(off('e3'))
    tag=' fitted' if k[1] in FIT and '22' in k[0] else ''
    print('  %-40s %6.2f (%.2f) | %s | less %+6.2f (%.2f) worse %+.1f%s'%(k[1],M,E,' '.join('%6.2f %+5.1f'%(d[a][2],off(a)) for a in F),g,ge,wo,tag))
