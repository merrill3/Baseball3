# 7b2f13 (667), part 3: 654's own cells read again. BENCH ARM ..: P0's 13 rows on the old bench (../r24-07b2f10/out/bench.txt) counted from the seasons, through of 1,000. CELLS ARM ..: the 192 cells by man, speed and feet aside (seas7.py's reader, as 654 ran it; out/cells-ARM.txt first, cells13.sh), against ../r24-07b2f10/out/cells.txt. Counts only.   python3 -I -W ignore cells13.py BENCH|CELLS ARM ..
import sys,re; MODE=sys.argv[1]; ARGS=sys.argv[2:]; import numpy as np
if MODE=='CELLS':
    def read(f):
        V={}
        for l in open(f):
            m=re.match(r'\s+(3B|SS|2B|1B)\s+(\d+) to\s+(\d+) (.*)',l)
            if m:
                for i,c in enumerate(re.findall(r'\s*(-?\d+);\s*(-?\d+)\(\s*([+-]?\s*\d+)\s+(\d+)\)|(      \.      )',m[4])): V[m[1],int(m[2]),i]=None if c[4] else (float(c[0]),float(c[1]),float(c[2].replace(' ','')),float(c[3]))
        return V
    old=read('../r24-07b2f10/out/cells.txt'); bad=lambda v,k=2:v is not None and abs(v[2])>k*max(v[3],1); B0=[k for k,v in old.items() if bad(v)]; print('654, today\'s game on `like`: %d of %d cells past 2 of their errors (an error under 1 counted as 1); past 3 %d'%(len(B0),sum(v is not None for v in old.values()),sum(bad(v,3) for v in old.values())))
    NF=['-25 out','-25-20','-20-15','-15-10','-10-5','-5-0','0-5','5-10','10-15','15-20','20-25','25 out']
    for a in ARGS:
        n=read('out/cells-%s.txt'%a); s=[k for k in B0 if bad(n.get(k))]; same=[k for k in s if n[k][2]*old[k][2]>0]; new=[k for k in n if bad(n[k]) and k not in B0]; print('%s: past 2 in all %d, past 3 %d; of the %d that failed then still fail %d (same side %d), no longer %d; new %d'%(a,sum(bad(v) for v in n.values()),sum(bad(v,3) for v in n.values()),len(B0),len(s),len(same),len(B0)-len(s),len(new)))
        for p in ('3B','SS','2B','1B'): print('   %s: failed then %d, still %d, new %d'%(p,sum(k[0]==p for k in B0),sum(k[0]==p for k in s),sum(k[0]==p for k in new)),'| still or new, ours less MLB of 100: '+'; '.join('%d up %s %+d'%(k[1],NF[k[2]],n[k][2]) for k in sorted(s+new) if k[0]==p and abs(n[k][2])>=5))
if MODE=='BENCH':
    NOPRINT=1; sys.path.insert(0,'../r24-07b2f12'); sys.argv=['x',ARGS[0]]; exec(open('../r24-07b2f12/ways12.py').read()); q=lambda t:re.findall(r'^  (.+?)\s+[\d.]+ of 100 balls \|\s*[\d.]+\s+[\d.]+\s+([+-][\d.]+) \(([\d.]+)\)',t,re.M); T=open('../r24-07b2f10/out/bench.txt').read(); P={n.strip():(float(a),float(b)) for n,a,b in q(T.split('== P0')[1].split('== Q0')[0])}; sm={'0 to 2':(-14.5,1.4),'2 to 4':(-8.8,1.7),'4 to 6':(-1.9,2.2),'6 to 8':(13.7,2.7),'8 to 45':(18.8,2.6)}   # by degrees: 654's smeared row, state.md 654 section 1
    U=usual(None,True); MM=[]
    for s in DR: m=mine(s); m['f'],m['near']=aside_(m,U); m['deg']=np.abs(m.g.values[:,None]-U[m.L.values.astype(int),state(m.bases)][...,0]).min(1); MM.append(m)
    R=[('%d to %d mph'%(a,b),'%d to %d mph'%(a,b),lambda z,a=a,b=b:(z.ev>=a)&(z.ev<b)) for a,b in ((0,80),(80,90),(90,98),(98,140))]+[('%d to %d degrees'%(a,b),None,lambda z,a=a,b=b:(z.deg>=a)&(z.deg<b)) for a,b in ((0,2),(2,4),(4,6),(6,8),(8,45))]+[('nearest: '+n,'nearest: '+n,lambda z,i=i:z.near==i) for i,n in ((2,'third'),(3,'short'),(1,'second'),(0,'first'))]
    O={}
    for a in ARGS:
        L=[]; V=None
        for s in DR: z=oursat(a,s+9); V=usual(z,False) if V is None else V; z['f'],z['near']=aside_(z,V); z['deg']=np.abs(z.g.values[:,None]-V[z.L.values.astype(int),state(z.bases)][...,0]).min(1); L.append(z)
        O[a]=L
    print('through, of 1,000 such balls, ours less MLB (error): 654\'s bench, P0 | the seasons: '+' | '.join(ARGS)); ct={a:[0,0,0] for a in ARGS}
    for n,k,f in R:
        w=P[k] if k else sm[n[:-8]]; t='  %-18s %+5.1f (%.1f)%s'%(n,*w,'*' if abs(w[0])>2*w[1] else ' ')
        for a in ARGS:
            v=[]
            for m,o in zip(MM,O[a]): x,y=m[f(m)],o[f(o)]; g=share(x,y,'thru'); v.append(10*(g[1]-g[0]))
            e=10*np.hypot(gerr(x,'thru'),100*np.sqrt(y.thru.mean()*(1-y.thru.mean())/len(y))); d=np.mean(v); t+=' | %+6.1f (%.1f)%s'%(d,e,'*' if abs(d)>2*e else ' '); F=abs(w[0])>2*w[1]; ct[a][0]+=F&(abs(d)>2*e); ct[a][1]+=F&(abs(d)<=2*e); ct[a][2]+=(not F)&(abs(d)>2*e)
        print(t)
    print('* past 2 errors. of the rows that failed then: '+'; '.join('%s still %d, no longer %d, new %d'%(a,*c) for a,c in ct.items()))
