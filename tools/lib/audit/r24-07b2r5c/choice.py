# 7b2r5c parts 3, 4, 5: what the mix is worth and what the choice is worth, in tries of 100; MLB's flies through the game's own parts; which flies make the surplus; outs.   python3 -W ignore choice.py > out/choice.txt
from lean import *
M,U=mlb(),ours(); E=np.r_[-9,np.arange(-.8,1.61,.2),9]; R=np.random.default_rng(5)
SETS=[('all',lambda d:d.m>-99),('none out',lambda d:d.outs==0),('one out',lambda d:d.outs==1),('left',lambda d:d.pos==7),('center',lambda d:d.pos==8),('right',lambda d:d.pos==9)]
def fitp(s,y):   # half of them go at a, with a normal's width w (nothing in the game reads this: a measure)
    def nll(p):
        if not .02<p[1]<3: return 1e9
        q=np.clip(PHI((s-p[0])/p[1]),1e-4,1-1e-4); return -(np.log(q)*y+np.log(1-q)*(1-y)).sum()
    return clock.nm(nll,[.1,.3])[0]
def split(m,u):   # tries: ours less MLB = the mix (at MLB's curve) + the curve (on our mix)
    a=np.bincount(np.digitize(m.s,E)-1,minlength=len(E)-1)/len(m); b=np.bincount(np.digitize(u.s,E)-1,minlength=len(E)-1)/len(u); f=lambda d,n:np.bincount(np.digitize(d.s,E)-1,d.went,minlength=len(E)-1)/np.maximum(1,np.bincount(np.digitize(d.s,E)-1,minlength=len(E)-1)); c,k=f(m,0),f(u,0); return 100*((b-a)*c).sum(),100*(b*(k-c)).sum()
def boot(f,*D,n=200): B=np.array([f(*[d.iloc[R.integers(0,len(d),len(d))] for d in D]) for _ in range(n)]); return B.std(0)
print('THE CURVE: half of them go at so many seconds over what the price says, width (error)')
for n,D in (('MLB',M),('MLB 2024 and 2025',M[M.year<2026]),('MLB 2026',M[M.year==2026]),('ours',U)): p=fitp(D.s.values,D.went.values*1.); e=boot(lambda d:fitp(d.s.values,d.went.values*1.),D,n=30); print('  %-18s %+.2f (%.2f), width %.2f (%.2f)'%(n,p[0],e[0],p[1],e[1]))
PM=fitp(M.s.values,M.went.values*1.)
print('\nPART 3a: ours less MLB, tries of 100 = the mix + the choice (error); and our flies weighted to MLB\'s mix')
for n,k in SETS:
    m,u=M[k(M)],U[k(U)]; a,b=split(m,u); ea,eb=boot(split,m,u)
    cut=lambda d:d.pos.values*10000+np.clip((d.far.values//25).astype(int),8,15)*100+np.digitize(d.s.values,np.r_[np.arange(-.8,1.61,.4)]); cm,cu=pd.Series(cut(m)).value_counts(normalize=True),pd.Series(cut(u)).value_counts(normalize=True); w=(cm/cu).reindex(cut(u)).fillna(0).values; miss=cm[~cm.index.isin(cu.index)].sum()
    print('  %-9s MLB %.1f ours %.1f: %+.1f = mix %+.1f (%.1f) + choice %+.1f (%.1f) | weighted (field, depth, seconds; %.1f of 100 of MLB\'s without a match) %.1f, outs of tries %.1f'%(n,100*m.went.mean(),100*u.went.mean(),100*(u.went.mean()-m.went.mean()),a,ea,b,eb,100*miss,100*np.average(u.went,weights=w),100*(w*u.o).sum()/(w*u.went).sum()))
# 3b MLB's flies through the game's own parts
g=U[U.spare==U.pos]; rs=(g.own-ruler(g,spot=False)[0]).values; J=(g.est-g.true).values; AR={p:g.arm[g.pos==p].values for p in (7,8,9)}; SPD=g.v.values; sp=(ruler(g,spot=False)[0]-g.m).values
def go(d,parts=0,luck=0.,more=0.,reps=20,turn=.45,err=None):
    T,O,N=0,0,0; t=[]
    for _ in range(reps):
        x=d.copy(); n=len(x)
        if parts: x['arm']=[R.choice(AR[p]) for p in x.pos]; x['v']=R.choice(SPD,n)
        m=ruler(x)[0].values if parts else x.m.values
        if turn!=.45: m=m-(.45-turn)*np.clip((x.ang.values-30)/90,0,1)
        if parts: m=m+R.choice(rs,n)+R.choice(sp,n)
        m=m+luck*R.standard_normal(n); w=m+(R.choice(J,n) if err is None else err*R.standard_normal(n))>x.ask.values+more; o=w&(R.random(n)>1/(1+np.exp(-np.clip(m/.07,-60,60)))); T+=w.sum(); O+=o.sum(); N+=n
    return 100*T/N,100*O/max(1,T)
print("\nPART 3b: MLB's own flies, through (tries of 100, outs of 100 tries):  MLB did %.1f, %.1f"%(100*M.went.mean(),100*M.o.sum()/M.went.sum()))
wd=np.sqrt(PM[1]**2-J.std()**2)
for n,kw in (("the paper's parts (his arm, his legs), our runner's choice",{}),("the game's arms, legs, exchange, spots",dict(parts=1)),("... + luck %.2f s, so our curve is as wide as MLB's"%wd,dict(parts=1,luck=wd)),("... + he asks %+.2f s more, no luck"%PM[0],dict(parts=1,more=PM[0])),("... + both",dict(parts=1,luck=wd,more=PM[0])),("... + 561's luck, .50 s",dict(parts=1,luck=.5)),("... + 561's luck, and the turn 570 fitted (.34, not the ruled .45)",dict(parts=1,luck=.5,turn=.34))):
    r=go(M,**kw); print('  %-68s %.1f %.1f | '%(n,*r)+' '.join('%s %.0f'%(k,go(M[f(M)],**dict(kw,reps=8))[0]) for k,f in SETS[1:]))
print('  %-68s %.1f %.1f | '%("our own flies, with both (a check, not a candidate)",*go(U[U.spare==U.pos],luck=wd,more=PM[0]))+' '.join('%s %.0f'%(k,go(U[(U.spare==U.pos)&f(U)],luck=wd,more=PM[0],reps=8)[0]) for k,f in SETS[1:])+'   (MLB '+' '.join('%.0f'%(100*M[f(M)].went.mean()) for k,f in SETS[1:])+')')
print("\nPART 4: the surplus by kind of fly. Share of flies (MLB, ours) | tries (MLB, ours) | at MLB's mix of seconds inside the kind, ours less MLB (error) | half and width, MLB | what the kind adds to the %.1f"%(100*(U.went.mean()-M.went.mean())))
K=[('under 250 ft',lambda d:d.far<250),('250 to 290',lambda d:d.far.between(250,290,inclusive='left')),('290 to 330',lambda d:d.far.between(290,330,inclusive='left')),('330 up',lambda d:d.far>=330),
 ('launch 20 or less',lambda d:d.la<=20),('20 to 35',lambda d:(d.la>20)&(d.la<=35)),('35 to 50',lambda d:(d.la>35)&(d.la<=50)),('over 50',lambda d:d.la>50),
 ('ran under 35 ft',lambda d:d.ran<35),('35 to 65',lambda d:d.ran.between(35,65,inclusive='left')),('65 up',lambda d:d.ran>=65),
 ('ran in (angle under 45)',lambda d:d.ang<45),('across (45 to 120)',lambda d:d.ang.between(45,120)),('back (over 120)',lambda d:d.ang>120),
 ('foul or on the line (42 up)',lambda d:d.dir.abs()>=42),('corner (30 to 42)',lambda d:d.dir.abs().between(30,42,inclusive='left')),('gap (10 to 30)',lambda d:d.dir.abs().between(10,30,inclusive='left')),('straight (under 10)',lambda d:d.dir.abs()<10),
 ('slow runner (under 27)',lambda d:d.v<27),('27 to 28.3',lambda d:d.v.between(27,28.3,inclusive='left')),('fast (28.3 up)',lambda d:d.v>=28.3),
 ('arm under 86',lambda d:d.arm<86),('86 to 90',lambda d:d.arm.between(86,90,inclusive='left')),('90 up',lambda d:d.arm>=90),
 ('behind by 3 or more',lambda d:d['diff']<=-3),('within 2',lambda d:d['diff'].abs()<=2),('ahead by 3 or more',lambda d:d['diff']>=3),
 ('a man on second too',lambda d:(d.occ&2)>0),('second empty',lambda d:(d.occ&2)==0)]
def choice(m,u):   # at MLB's mix of seconds
    i,j=np.digitize(m.s,E)-1,np.digitize(u.s,E)-1; a=np.bincount(i,minlength=len(E)-1); b=np.bincount(j,minlength=len(E)-1); c=np.bincount(i,m.went,minlength=len(E)-1)/np.maximum(1,a); k=np.bincount(j,u.went,minlength=len(E)-1)/np.maximum(1,b); q=(a>0)&(b>0); return 100*(a*(k-c))[q].sum()/a.sum()
for n,k in K:
    m,u=M[k(M)],U[k(U)]; p=fitp(m.s.values,m.went.values*1.); print('  %-28s %4.1f %4.1f | %5.1f %5.1f | %+5.1f (%.1f) | %+.2f %.2f | %+.1f'%(n,100*len(m)/len(M),100*len(u)/len(U),100*m.went.mean(),100*u.went.mean(),choice(m,u),boot(choice,m,u,n=100),p[0],p[1],100*(len(u)/len(U)*u.went.mean()-len(m)/len(M)*m.went.mean())-(100*len(u)/len(U)-100*len(m)/len(M))*M.went.mean()))
print('\nPART 5: outs of 100 tries, and of all the outs how many come at so many seconds over his ask')
for a,b in ((-9,-.2),(-.2,.2),(.2,.4),(.4,.8),(.8,9)):
    print('  %4.1f to %4.1f '%(a,b)+' | '.join('%s: tries %4.1f of 100 flies here, outs of tries %4.1f, %4.1f of 100 outs'%(n,100*x.went.mean(),100*x.o.sum()/max(1,x.went.sum()),100*x.o.sum()/d.o.sum()) for n,d in (('MLB',M),('ours',U)) for x in [d[(d.s>=a)&(d.s<b)]]))
for n,k in SETS: print('  %-9s MLB %.1f [%d]  ours %.1f [%d]'%(n,100*M[k(M)].o.sum()/M[k(M)].went.sum(),M[k(M)].o.sum(),100*U[k(U)].o.sum()/U[k(U)].went.sum(),U[k(U)].o.sum()))
f=U[U.spare!=U.pos]; print('\nThe ball loose after the catch (someone else throws): %d of %d flies; tries %.0f of 100, outs %d'%(len(f),len(U),100*f.went.mean(),f.o.sum()))
