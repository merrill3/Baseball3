# 7b2f53 (721): part 1, MLB only, a to f.   python3 -I -W ignore part1.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib53 import *
proof46(sys.argv[1] if len(sys.argv)>1 else 't16f'); m=low(mlb53()); r=runners(m,['v']); say=out('part1.txt'); F=lambda d,b:d[d.b==b]
T=lambda *a:say(*a,top=True); r2=F(r,2); BL=(('under 5',-99,5),('5 to 10',5,10),('10 to 17',10,17),('17 to 25',17,25)); W2=(('under 10',-99,10),('10 to 25',10,25),('under 25',-99,25))
g=lambda z:'taken %s | empty %s | gap %+.1f (%.1f)'%(cell(z[z.f]),cell(z[~z.f]),*gap(z[z.f],z[~z.f]))
T('a. MAN ON SECOND: FIRST TAKEN, EMPTY')
for n,ps in (('four',FOUR),('corners',CORN),('middle',MID)):
    for l,lo,hi in BL+W2: z=r2[r2.who.isin(ps)&(r2.la>=lo)&(r2.la<hi)]; T('  %-8s%-9s %s'%(n,l,g(z)))
T('b. WHO MADE THE OUT (doubled-off runners)'); k=m[m.db]; say('  named fielders on these plays:',k.men.value_counts().to_dict()); T('  the first man named is the one the row names, of 100: %.1f of %d; no man named %d'%(100*(k.one==k.who)[k.men>0].mean(),(k.men>0).sum(),(k.men==0).sum()))
r['men'],r['last']=m.men.reindex(r.i).values,m['last'].reindex(r.i).values; r2=F(r,2)
def who(n,z):
    c,z=len(z),z[z.db]; own=(z.men==1)|((z.men>1)&(z['last']==z.who)); thr=z[~own&(z.men>1)]
    T('  %-26s catches %4d: out %3d; own foot %3d (%.1f of 100 catches), throw %3d (%.1f); taken by %s; not read %d'%(n,c,len(z),own.sum(),100*own.sum()/max(c,1),len(thr),100*len(thr)/max(c,1),' '.join('%s %d'%(nm46.get(int(a),'catcher'),b) for a,b in thr['last'].value_counts().items()),(z.men==0).sum()))
for t,w in ((True,'first taken'),(False,'first empty')):
    for p in (1,3,4,6,5): who('second, %s, by %s'%(w,nm46[p]),r2[(r2.f==t)&(r2.who==p)])
for p in (1,3,4,6,5): who('first, by '+nm46[p],r[(r.b==1)&(r.who==p)])
T('c. ONE RUNNER A PLAY'); st=(m.on1*1+m.on2*2+m.on3*4).astype(int); m['st']=st; r['st']=st.reindex(r.i).values
for s,n in ((4,'third only'),(5,'first and third'),(6,'second and third'),(7,'full')): T('  man on third, %-17s %s'%(n,cell(r[(r.b==3)&(r.st==s)])))
for s,n in ((1,'first only'),(5,'first and third'),(3,'first and second'),(7,'full')): T('  man on first, %-17s %s'%(n,cell(r[(r.b==1)&(r.st==s)])))
for s,n in ((2,'second only'),(6,'second and third'),(3,'first and second'),(7,'full')): T('  man on second, %-16s %s'%(n,cell(r[(r.b==2)&(r.st==s)])))
for o in (None,0,1):
    z=m if o is None else m[m.outs==o]; f=z[z.st==7]; L=[sh(z[z.st==s]) for s in (1,2,4)]; a=sh(f); S=sum(x[0] for x in L); e=sum(x[1]**2 for x in L)**.5; n1=z[z.st.isin([1,2,4])]
    T('  full, outs %s: any base %s; by base %s; two at once %d | lone rates %s, sum %.1f (%.1f), any man alone %s | any less sum %+.1f (%.1f)'%('all' if o is None else o,cell(f),' '.join('%.1f'%(100*f['db%d'%b].mean()) for b in (1,2,3)),(f.db1*1+f.db2*1+f.db3*1>1).sum(),' '.join('%.1f'%x[0] for x in L),S,e,cell(n1),a[0]-S,np.hypot(a[1],e)))
T('  any base by state: '+'; '.join('%s %s'%(n,cell(m[m.st==s])) for s,n in ((3,'first and second'),(5,'first and third'),(6,'second and third'))))
T('d. WHO CATCHES IT, of 100, man on second: pitcher first second short third')
for t,w in ((True,'taken'),(False,'empty')): z=r2[r2.f==t]; q=[(z.who==p).mean() for p in (1,3,4,6,5)]; T('  first %s: %s of %d'%(w,'; '.join('%.1f (%.1f)'%(100*x,100*(x*(1-x)/len(z))**.5) for x in q),len(z)))
T('e. THE RUNNER\'S SPEED (slow under 26.5 | 26.5 to 28 | 28 up)')
for n,z in (('middle, first taken',r2[r2.f&r2.who.isin(MID)]),('corners, first empty',r2[~r2.f&r2.who.isin(CORN)]),('middle, first empty',r2[~r2.f&r2.who.isin(MID)]),('corners, first taken',r2[r2.f&r2.who.isin(CORN)]),('first only',r[r.st==1])):
    y=z[z.v.notna()]; a=[y[(y.v>=lo)&(y.v<hi)] for lo,hi in ((0,26.5),(26.5,28),(28,99))]; x=y.v-y.v.mean(); b=100*(x*y.db).sum()/(x*x).sum(); e=100*((x*x*(y.db-y.db.mean())**2).sum())**.5/(x*x).sum(); T('  %-21s %s | slow less fast %+.1f (%.1f) | a ft/s more %+.2f (%.2f) | no speed for %d'%(n,' | '.join(cell(q) for q in a),*gap(a[0],a[2]),b,e,z.v.isna().sum()))
T('f. OUTS: none | one')
for b in (1,2,3): z=F(r,b); T('  base %d: %s | %s | one less none %+.1f (%.1f)'%(b,cell(z[z.outs==0]),cell(z[z.outs==1]),*gap(z[z.outs==1],z[z.outs==0])))
