# question 11: fills q11-facts.tpl with the tables in out/, so no number in a table is typed.   python3 q11-make.py
import re
rd=lambda f:open('out/'+f).read().split('\n')
out=[]; w=out.append
def shift(f):
    L=[]
    for l in rd(f)[1:]:
        m=re.match(r'\s+(85 up, all|85 up, vs R|85 up, vs L|85 to 98|98 up)\s+(\S+ \S+)\s+d\s+(\S+) \((\S+) (\S+)\) n\s+(\d+) \| n\s+(\S+) \(.*?\) n\s+\d+ \| c\s+(\S+) \((\S+) (\S+)\)',l)
        if m: L.append(m.groups())
    return L
a,b=shift('q11-shift.txt'),shift('q11-shift-2026.txt'); assert len(a)==len(b)==14
N={'3B hole':'Third, toward the hole','3B line':'Third, toward the line','SS hole':'Short, toward the hole','SS middle':'Short, toward the middle','2B middle':'Second, toward the middle','2B first':'Second, toward first'}
G={'3B hole':'glove','3B line':'bare hand','SS hole':'bare hand','SS middle':'glove','2B middle':'bare hand','2B first':'glove'}
K={'85 up, all':'','85 up, vs R':', right-handed batters','85 up, vs L':', left-handed batters','85 to 98':', 85 to 98 mph','98 up':', 98 mph up'}
A=['   %-48s %-10s %-28s %-7s %-22s | %-28s %-7s %s'%('','side','2024-25: ours less MLB','nearest','charging alone','2026: ours less MLB','nearest','charging alone')]
for x,y in zip(a,b): A.append('   %-48s %-10s %-28s %-7s %-22s | %-28s %-7s %s'%(N[x[1]]+K[x[0]],G[x[1]],'%s (%s %s), %s plays'%(x[2],x[3],x[4],x[5]),x[6],'%s (%s %s)'%(x[7],x[8],x[9]),'%s (%s %s), %s plays'%(y[2],y[3],y[4],y[5]),y[6],'%s (%s %s)'%(y[7],y[8],y[9])))
def stop3(f):
    L=rd(f); r=[]
    for h in ('3B toward the hole','3B toward the line'):
        i=L.index(h); r.append('   '+h.replace('3B','Third,')+', 85 mph up')
        for l in L[i+1:i+6]: r.append('   '+l.strip())
    return r
def rows(f): return [l.rstrip() for l in rd(f)[1:] if l.strip()]
def st(f):
    r=[]
    for l in rows(f):
        t,q=l.split('hole side 0-5 5-10 10-15 15-20 20-27 ft:'); h,k=q.split(' | line side: '); r.append('   %-36s %s  ||  %s'%(('   ' if t.startswith('    ') else '')+t.strip(),h.strip('\n'),k))
    return r
def dirt(f):
    L=rd(f); r=['   degrees                      '+' '.join('%8s'%('%d..%d'%(d,d+4)) for d in range(-46,-10,4))]
    for i,l in enumerate(L):
        if re.match('(90 to 98|98 to 130) mph',l):
            r.append('   '+l.split('|')[0].strip().replace('98 to 130 mph','98 mph up').replace('against R','right-handed batters').replace('against L','left-handed batters'))
            n=l.split('MLB plays')[1].split(); r.append('      %-22s   '%'MLB plays'+' '.join('%8s'%v for v in n[:9]))
            for q in L[i+1:i+6]:
                nm,rest=q.split(' MLB '); m,o=rest.split('| v0-3'); r.append('      %-22s   '%nm.strip()+' '.join('%8s'%('%s %s'%(u,v)) for u,v in list(zip(m.split(),o.split()))[:9]))
    return r
P=open('q11-facts.tpl').read()
for k,v in dict(A=A,B1=stop3('stop3.txt'),B2=stop3('stop3-2026.txt'),C1=st('q11-stop.txt'),C2=st('q11-stop-2026.txt'),D1=dirt('q11-dir.txt'),D2=dirt('q11-dir-2026.txt')).items(): P=P.replace('@%s@'%k,'\n'.join(v))
assert '@' not in P; open('q11-facts.md','w').write(P)
