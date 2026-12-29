# 7b2q4 parts 2 and 4: a man not forced on an infielder's grounder, MLB (each year, all) and ours (hbfw, 631 to 634).   python3 -I -W ignore tables.py [ARM] > out/tables.txt
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib639 import *
A=sys.argv[1] if len(sys.argv)>1 else 'hbfw'; M,O=mlb(),ours(A)
V=[('r','held'),('r','up'),('r','out'),('r','oth'),('r','over'),('d','first'),('d','him'),('d','both'),('d','none'),('d','error')]
def line(n,m,o,k,v):
    c=lambda t:t if t=='d' else 'r%d'%k
    f=lambda x:pct(x,c(v[0]),v[1]); print('   %-34s %-7s %s | %5.1f (%.1f) | %5.1f (%.1f)'%(n,v[1],' '.join('%5.1f'%f(m[m.y==y]) for y in (2024,2025,2026)),f(m),err(m,f),f(o),err(o,f)))
def block(n,m,o,k,vs=V):
    print('%s: plays MLB %s = %d, ours %d'%(n,' '.join(str((m.y==y).sum()) for y in (2024,2025,2026)),len(m),len(o)))
    for v in vs: line('',m,o,k,v)
S=[('2',2),('3',3),('13',3),('23',3),('23',2)]; Q=[('r','held'),('r','up'),('r','out')]
print('MLB 2024 2025 2026 | all (error) | ours (error), of 100 plays. The man asked about is named; defense: first = the batter only, him = a man not forced only.')
for st,k in S:
    for u in (0,1): block('ON %s, %d out, the man on %d'%(st,u,k),M[(M.st==st)&(M.outs==u)],O[(O.st==st)&(O.outs==u)],k)
print('\nTWO OUT, out on him'); 
for st,k in S: m,o=M[(M.st==st)&(M.outs==2)],O[(O.st==st)&(O.outs==2)]; line('on %s, man on %d (%d, %d)'%(st,k,len(m),len(o)),m,o,k,('r','out'))
m1,o1=M[M.outs<2],O[O.outs<2]; print('\nEVERY CUT BELOW leaves out plays where the inning ended on others (his end means nothing)')
def cut(t,cs,ks=S):
    print('\n'+t)
    for st,k in ks:
        for n,f in cs:
            m,o=m1[m1.st==st],o1[o1.st==st]; m,o=m[f(m)&(m['r%d'%k]!='over')],o[f(o)&(o['r%d'%k]!='over')]; g=lambda x:' '.join('%5.1f'%pct(x,'r%d'%k,v) for v in ('held','up','out')) ; print('  on %-3s man on %d %-26s MLB %5d %s (out %.1f) | ours %5d %s (out %.1f) | by year out %s up %s'%(st,k,n,len(m),g(m),err(m,lambda x:pct(x,'r%d'%k,'out')),len(o),g(o),err(o,lambda x:pct(x,'r%d'%k,'out')),' '.join('%.1f'%pct(m[m.y==y],'r%d'%k,'out') for y in (2024,2025,2026)),' '.join('%.0f'%pct(m[m.y==y],'r%d'%k,'up') for y in (2024,2025,2026))))
cut('BY WHO HAD IT (held, up, out), under two out',[(n,(lambda p:lambda x:x.pos==p)(p)) for n,p in (('pitcher',1),('catcher',2),('first',3),('second',4),('third',5),('short',6))])
cut('BY SIDE of second base',[('front (left of second)',lambda x:x.dir<0),('behind (right)',lambda x:x.dir>=0)]+[('dir %d to %d'%(a,a+15),(lambda a:lambda x:x.dir.between(a,a+15,inclusive='left'))(a)) for a in range(-45,45,15)])
cut('BY SPEED off the bat',[('%d to %d mph'%(a,b),(lambda a,b:lambda x:x.ev.between(a,b,inclusive='left'))(a,b)) for a,b in ((0,70),(70,80),(80,90),(90,100),(100,125))])
cut('BY SCORE (defense) AND INNING',[('to the 6th',lambda x:x.inning<7),('7th on, within 1',lambda x:(x.inning>=7)&(x['diff'].abs()<=1)),('7th on, else',lambda x:(x.inning>=7)&(x['diff'].abs()>1)),('ahead by 3 or more',lambda x:x['diff']>2),('ahead by 1 or 2',lambda x:x['diff'].between(1,2)),('level',lambda x:x['diff']==0),('behind by 1 or 2',lambda x:x['diff'].between(-2,-1)),('behind by 3 or more',lambda x:x['diff']<-2)])
print('\nTHE BATTER, under two out: second or better on a play not a double; safe at all')
for st in ('2','3','13','23'):
    m,o=m1[m1.st==st],o1[o1.st==st]; f=lambda x:100*((x.eB>=2)&(x.events!='double')).mean() if 'events' in x else 100*(x.eB>=2).mean(); s=lambda x:100*(~x.batout).mean(); print('  on %-3s second: MLB %s all %.1f (%.1f), ours %.1f (%.1f) | safe: MLB %.1f, ours %.1f'%(st,' '.join('%.1f'%f(m[m.y==y]) for y in (2024,2025,2026)),f(m),err(m,f),f(o),err(o,f),s(m),s(o)))
print('\nPLAYS A LEAGUE-SEASON (both parks out, so times 30/29 and 30/28)'); a=lambda x:len(x)/3*30/29; b=lambda x:len(x)/4*30/28
for n,f in [('all such plays',lambda x:x.outs>=0)]+[('  under two out',lambda x:x.outs<2)]+[('  out on him: '+n,g) for n,g in (('man on 3',lambda x:(x.outs<2)&(x.r3=='out')),('man on 2',lambda x:(x.outs<2)&(x.r2=='out')),('either, two out',lambda x:(x.outs==2)&((x.r2=='out')|(x.r3=='out'))),('another way',lambda x:(x.r2=='oth')|(x.r3=='oth')))]+[('  an error, any',lambda x:x.err),('  all safe, no error, under two out',lambda x:(x.outs<2)&(x.d=='none')),('  batter to second, no double',lambda x:(x.eB>=2)&(x.events!='double') if 'events' in x else x.eB>=2)]: print('%-40s MLB %s all %.0f | ours %.0f'%(n,' '.join('%d'%(f(M)&(M.y==y)).sum() for y in (2024,2025,2026)),a(M[f(M)]),b(O[f(O)])))
