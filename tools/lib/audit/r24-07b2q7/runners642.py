# 7b2q7 part 1: MLB's runners one by one, second alone.   python3 -I -W ignore runners642.py > out/runners.txt      (counts only; no names)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib642 import *
d=plays(); d['h']=habit(d); d['x']=d.go-d.h; Y=(2024,2025,2026); print('plays',len(d),{y:int((d.y==y).sum()) for y in Y},'| no sprint speed',int(d.v.isna().sum()),'| goes of 100: %.1f, years %s'%(100*d.go.mean(),' '.join('%.1f'%(100*d[d.y==y].go.mean()) for y in Y)))
def ln(n,k): print('  %-26s %5d plays | goes %5.1f | on one mix of balls %+5.1f (%.1f) | years %s'%(n,len(k),100*k.go.mean(),100*k.x.mean(),100*k.x.std()/len(k)**.5,' '.join('%+5.1f'%(100*k[k.y==y].x.mean()) for y in Y)))
print('\nBY SLICE (from the third-base line round), every fielder: goes, years; the pitcher\'s ball apart; the others')
for s in range(10): k=d[d.sl==s]; f=lambda q:'%.0f (%d)'%(100*q.go.mean(),len(q)) if len(q)>=20 else '- (%d)'%len(q); print('  %-12s %-10s years %-30s | pitcher, catcher %-9s | infielders %s'%(N10[s],f(k),' '.join(f(k[k.y==y]) for y in Y),f(k[k.P]),f(k[~k.P])))
print('\nBY HIS SPRINT SPEED (cut over the plays)'); q=d[d.v.notna()].copy(); c=np.quantile(q.v,[0,.1,1/3,2/3,.9,1]); print('  cuts, ft/s: tenth %.1f, thirds %.1f %.1f, tenth %.1f; middle %.1f, sd over plays %.2f'%(c[1],c[2],c[3],c[4],q.v.median(),q.v.std()))
def diff(a,b): return 100*(a.go.mean()-b.go.mean()),100*(a.x.mean()-b.x.mean()),100*(a.x.var()/len(a)+b.x.var()/len(b))**.5
for n,w in (('all',q),('in front of him',q[q.side=='front']),('... not the pitcher\'s',q[(q.side=='front')&~q.P]),('... the pitcher\'s',q[(q.side=='front')&q.P]),('behind him',q[q.side=='behind'])):
    print(' '+n); S=dict(slow=w[w.v<=c[2]],mid=w[(w.v>c[2])&(w.v<=c[3])],fast=w[w.v>c[3]]); 
    for a,b in (('slowest tenth',w[w.v<=c[1]]),('slow third',S['slow']),('middle third',S['mid']),('fast third',S['fast']),('fastest tenth',w[w.v>c[4]])): ln(a,b)
    print('   fast less slow: %+.1f, on one mix %+.1f (%.1f); years %s; tenths %+.1f on one mix'%(diff(S['fast'],S['slow'])+(' '.join('%+.1f'%diff(S['fast'][S['fast'].y==y],S['slow'][S['slow'].y==y])[1] for y in Y),diff(w[w.v>c[4]],w[w.v<=c[1]])[1])))
print('\nBY SLICE: fast third less slow third, goes of 100 (error)'); 
for s in range(10): a,b=q[(q.sl==s)&(q.v>c[3])],q[(q.sl==s)&(q.v<=c[2])]; z=diff(a,b); print('  %-12s %3.0f %3.0f  %+5.1f (%.1f)'%(N10[s],100*b.go.mean(),100*a.go.mean(),z[1],z[2]))
def irls(q,X):
    b=np.zeros(X.shape[1])
    for _ in range(40): p=1/(1+np.exp(-np.clip(X@b,-20,20))); W=p*(1-p)+1e-9; b=b+np.linalg.solve(X.T@(X*W[:,None])+1e-8*np.eye(X.shape[1]),X.T@(q.go.values-p))
    p=1/(1+np.exp(-X@b)); return b,np.linalg.inv(X.T@(X*(p*(1-p))[:,None])+1e-8*np.eye(X.shape[1])),p,-2*np.sum(q.go*np.log(p)+(1-q.go)*np.log(1-p))
def D(q): return (q.cell.values[:,None]==np.array([c for c in np.unique(q.cell) if 0<q[q.cell==c].go.mean()<1]))*1.
q=q[q.groupby('cell').go.transform('mean').between(1e-9,1-1e-9)].copy(); X=D(q); zv=(q.v.values-27)[:,None]; b0=irls(q,X)
print('\nIN ONE FIT (log-odds; the slice and the pitcher\'s ball in it). His speed, a ft/s:')
for n,w in (('all',q),)+tuple((str(y),q[q.y==y]) for y in Y)+(('infielders\' balls in front',q[(q.side=='front')&~q.P]),('the pitcher\'s',q[q.P]),('behind, infielders',q[(q.side=='behind')&~q.P])): Z=D(w); b,C,_,_=irls(w[w.cell.isin(np.unique(w.cell))],np.c_[Z,w.v-27]); print('  %-28s %+.3f (%.3f)'%(n,b[-1],C[-1,-1]**.5))
print('\nBY OUTS, SCORE AND INNING'); d['lead']=-d['diff']; late=(d.inning>=7)
for n,k in (('none out',d.outs==0),('one out',d.outs==1),('innings 1 to 6',~late),('7 on',late),('late and close (7 on, 1)',late&(d.lead.abs()<=1)),('... tied',late&(d.lead==0)),('ahead by three or more',d.lead>=3),('behind by three or more',d.lead<=-3),('within two',d.lead.abs()<=2),('... late, behind three',late&(d.lead<=-3))): ln(n,d[k])
for n,a,b in (('one out less none',d.outs==1,d.outs==0),('late and close less rest',late&(d.lead.abs()<=1),~(late&(d.lead.abs()<=1))),('behind by three less within two',d.lead<=-3,d.lead.abs()<=2),('ahead by three less within two',d.lead>=3,d.lead.abs()<=2)): z=diff(d[a],d[b]); print('  %-32s on one mix %+.1f (%.1f)'%(n,z[1],z[2]))
print('\nTHE SPREAD BETWEEN RUNNERS'); q=q.assign(p0=b0[2]); b1=irls(q,np.c_[X,zv]); q['p1']=b1[2]; r=np.random.default_rng(7)
for nm,p in (('one shared habit by slice','p0'),('the same with his speed in it','p1')):
    for k in (15,20):
        g=q.groupby('who2').go.transform('size')>=k; w=q[g]; ids=w.who2.astype('category').cat.codes.values; n=np.bincount(ids); f=lambda y:np.percentile(100*np.bincount(ids,y)/n,[10,50,90]); o=f(w.go.values); sh=lambda y:100*np.bincount(ids,y-w[p].values)/n; so=np.percentile(sh(w.go.values),[10,50,90])
        T=[]; U=[]; V=[]
        for _ in range(2000): y=(r.random(len(w))<w[p].values)*1.; T.append(f(y)); u=sh(y); U.append(np.percentile(u,[10,50,90])); V.append(u.std())
        T,U,V=map(np.array,(T,U,V)); a,c0=T[:,2]-T[:,0],U[:,2]-U[:,0]; print('  %-30s runners with %d or more: %d | seen 10th 50th 90th %.0f %.0f %.0f (spread %.1f); chance alone %.0f %.0f %.0f (%.1f, 90 of 100 leagues %.1f to %.1f; as wide as seen %.1f of 100) | less his mix: seen spread %.1f sd %.1f; chance %.1f sd %.1f (wider %.1f of 100)'%(nm,k,len(n),*o,o[2]-o[0],*T.mean(0),a.mean(),*np.percentile(a,[5,95]),100*(a>=o[2]-o[0]).mean(),so[2]-so[0],sh(w.go.values).std(),c0.mean(),V.mean(),100*(V>=sh(w.go.values).std()).mean()))
    v,e,c5=pairsd(q,q.go-q[p]); print('    beyond chance, all runners, by pairs: sd %.1f of 100 (variance %.5f, error %.5f; 90 of 100: sd %.1f to %.1f); years alone %s'%(sd(v),v,e,sd(c5[0]),sd(c5[1]),' '.join('%.1f'%sd(pairs(q[q.y==y],(q.go-q[p])[q.y==y])[0]) for y in Y)))
    for nn,m in (('in front',q.side=='front'),('in front, infielders\'',(q.side=='front')&~q.P),('behind',q.side=='behind')): v,e,c5=pairsd(q[m],(q.go-q[p])[m]); print('      %-24s sd %.1f (variance %.5f, error %.5f)'%(nn,sd(v),v,e))
