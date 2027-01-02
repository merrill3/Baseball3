# 7b2g12 (755), chosen AFTER parts 1 to 3 were seen: what the narrowing turn is made of and whether the unread fouls make it; the extra fouls with the band held.   python3 -I -B -W ignore after.py
import sys,os,io,contextlib; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib755 import *
with contextlib.redirect_stdout(io.StringIO()): import part2 as p
M,U=p.M,p.U
def sd(q,v,mixq,fill=None):
    w=p.wts(q,mixq)[0]; x=q[v].values.copy(); i=np.ones(len(q),bool)
    if fill is not None: n=q.la.isna().values&(q.res==1).values; x[n]=fill(q,n)
    i=np.isfinite(x); r=[]
    for j in range(9): k=i&(q.s==j).values; a=(x[k]*w[k]).sum()/w[k].sum(); r.append(np.sqrt((w[k]*(x[k]-a)**2).sum()/w[k].sum()))
    return np.array(r)
g=np.random.default_rng(7)
def low(q,n): # unread fouls given the turn of a random read foul launched under -20
    t=q.u.values[((q.res==1)&(q.la<-20)).values]; return g.choice(t,n.sum())
def anyf(q,n): t=q.u.values[((q.res==1)&q.la.notna()).values]; return g.choice(t,n.sum())
def out(n,r): line(n,r); print('       +4 over -4: %.3f'%(r[6]/r[2]))
line('step',p.ST,'%+5d')
for n,q in (('MLB',M),('ours',U)):
    out(n+' turn, read balls',sd(q,'u',M))
    if n=='MLB': out('  unread fouls as beaten down',sd(q,'u',M,low)); out('  unread fouls as any read foul',sd(q,'u',M,anyf))
    out('  launch alone',sd(q,'la',M)); out("  the bat's climb alone",sd(q[q.la.notna()].reset_index(drop=True),'aa',M))
    for t,f in (('fair balls',q.res==2),('fouls',q.res==1)): x=q[f].reset_index(drop=True); out('  turn, %s'%t,sd(x,'u',M[(M.res==(2 if t[1]=='a' else 1))].reset_index(drop=True)))
    for k in range(3): x=q[q.kind==k].reset_index(drop=True); out('  turn, '+KN[k],sd(x,'u',M[M.kind==k].reset_index(drop=True)))
    for y in sorted(q.y.unique()): out('  turn, %d'%y,sd(q[q.y==y].reset_index(drop=True),'u',M))
print('\nturn past 30 either way, of 100 read balls'); [[line(n+t,p.sh(q,p.wts(q,M)[0]*1,f(q).values)) for t,f in ((' under -30',lambda q:q.u<-30),(' -30 to 30',lambda q:q.u.between(-30,30)),(' over 30',lambda q:q.u>30))] for n,q in (('MLB',M),('ours',U))]
print('\nfouls 25 up, slow (-8 to -4) less fast (+4 to +8), points of 100 touched, by band with the band HELD (each band at MLB\'s own share of balls) | sum | other-way two bands, share of the sum')
for n,q in [('MLB',M),('ours',U)]+[('MLB %d'%y,M[M.y==y]) for y in (2024,2025,2026)]:
    r=[]
    for j in range(5): a=q[q.b==j].reset_index(drop=True); z=p.sh(a,p.wts(a,M[M.b==j])[0],((a.res==1)&(a.la>=25)).values); r.append((z[:3].mean()-z[6:].mean())*(M.b==j).mean())
    print('  %-9s'%n,' '.join('%+.1f'%v for v in r),'| %+.1f | %.0f'%(sum(r),100*(r[0]+r[1])/sum(r)))
print('\nshare of touched balls by band at a slow (-8 to -4) and a fast (+4 to +8) swing, same depth, kind, strikes')
for n,q in (('MLB',M),('ours',U)): w=p.wts(q,M)[0]; z=np.array([p.sh(q,w,(q.b==j).values) for j in range(5)]); print('  ',n,'slow',*('%.1f'%v for v in z[:,:3].mean(1)),'| fast',*('%.1f'%v for v in z[:,6:].mean(1)))
