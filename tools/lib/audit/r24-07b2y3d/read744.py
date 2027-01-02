# 7b2y3d (744): y6 beside joined3 and MLB on 631 to 634: inputs read back, what an error costs, steals, runs.   python3 -I -W ignore read744.py > out/read744.txt   (after play744.sh hit; packs o741-ARM.pkl for rows744.py)
import sys,os,json,glob; H0=os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode=True; sys.path.insert(0,H0); sys.path.insert(0,H0+'/../r24-07b2y3a')
import lib729,builtins; was=builtins.open; lib729.open=lambda f,*a:was(str(f).replace('/root/w/r729/','/root/w/r744/'),*a)
from lib729 import *; from shares744 import kinds,KIND; H=H0
A=('y6','joined3','y6n','joined3n','y6f'); O={}; G={}; ST={}
for a in A:
    for f in glob.glob('/root/w/o7[24][91]-%s.pkl'%a): os.remove(f)
    o=ours(a); m=o.what.eq('wild')&o.by.ne(o.pos); o.loc[m,'what']='catch'; o['K']=o.what.where(o.what.isin(['fumble','wild','catch','feed'])&(o.foul==0)); d=o.what.eq('drop')&(o.foul==0); o.loc[d,'K']=np.where(o.by[d]>=7,'dropOut','dropIn'); O[a]=o; o.to_pickle('/root/w/o741-%s.pkl'%a)
    G[a]=pd.DataFrame([(s,sum(x['hr']),x['runs'],x['er']) for s in S for x in map(json.loads,was('/root/w/r744/%s-%d.ev'%(a,s))) if x.get('k')=='game'],columns='y h r er'.split()); ST[a]=pd.DataFrame([dict(y=s,**json.loads(l)) for s in S for l in was('/root/w/r744/%s-%d.st'%(a,s))])
M0=mlb(); M=kinds(M0); proof(M0,O); W=json.load(was(H+'/arms/y6.json')); S0=W['ERR.steal']; W=W['ERR.bases']; W['feed']=json.load(was('/root/w/feed744.json')); GM=M0.game_pk.nunique(); sea=lambda n,g:n*2430/g
def exp(k,occ,out):   # what the row gives on these bases and outs, pushes in: P(batter>1), P(from 1, 2+), P(from 2, 1+), P(from 2, home), P(from 3, home)
    w=W[k]; q=np.zeros(5)
    def go(i,behind,forced,bt,p,e):
        if p<=0: return
        if i==3: q[:]+=p*np.array([bt>1,e[0]>=3,e[1]>=3,e[1]==4,e[2]==4]); return
        if not occ>>i&1: go(i+1,behind,False,bt,p,e); return
        r=w['run'][i][bt>1]; r=r[(2 if forced else 0)+(out==2)] if isinstance(r[0],list) else r
        for j,x in enumerate(r): t=min(4,max(i+1+j,behind+1 if behind<4 else 4)); z=list(e); z[i]=t; go(i+1,t,forced,bt,p*x/sum(r),z)
    for b,p in enumerate(w['bat']): go(0,b+1,True,b+1,p/sum(w['bat']),[0,0,0])
    return q
CA={}
def rowsof(d,k):
    occ=d.occ.astype(int).values; o=d.o.astype(int).values; E=np.array([CA.setdefault((k,a,b),exp(k,a,b)) for a,b in zip(occ,o)]); r=[d['r%d'%i].astype(float).values for i in (1,2,3)]; bt=d.bt.astype(float).values
    return [(n,c,E[c,i],x[c]) for i,(n,c,x) in enumerate((('batter past first',occ>=0,bt>1),('from 1, two or more',occ&1>0,r[0]>=3),('from 2, one or more',occ&2>0,r[1]>=3),('from 2, home',occ&2>0,r[1]==4),('from 3, home',occ&4>0,r[2]==4)))]
print('\nI. INPUTS READ BACK, of 100: MLB counted | the row on MLB\'s own bases and outs || y6: the row on ours | got (error), gap in errors, n | y6n | joined3 got'); far=[]
for k in KIND:
    m=rowsof(M[M.K==k],k); y,yn,j=[rowsof(O[a][O[a].K==k],k) for a in ('y6','y6n','joined3')]; print(' %s: a season MLB %.0f, y6 %.0f, joined3 %.0f'%(k,sea((M.K==k).sum(),GM),*[sea((O[a].K==k).sum(),len(G[a])) for a in ('y6','joined3')]))
    if k=='feed': print('   (a read only: no row in the arm; "the row" is MLB\'s own, ours come from BALL.two.err)')
    for a,b,bn,c in zip(m,y,yn,j):
        f=lambda q:(100*q[2].mean(),100*q[3].mean(),100*(max(q[2].mean()*(1-q[2].mean()),1e-9)/len(q[2]))**.5,len(q[2])) if len(q[2]) else (np.nan,)*3+(0,); u,v=f(b),f(bn); z=lambda w:(w[1]-w[0])/w[2] if w[2]>.01 else 0.
        print('   %-20s %5.1f [%d] | %5.1f || %5.1f | %5.1f (%.1f) %+.1f, %d | %5.1f (%.1f) %+.1f | %5.1f'%(a[0],100*a[3].mean(),len(a[3]),100*a[2].mean(),u[0],u[1],u[2],z(u),u[3],v[1],v[2],z(v),100*c[3].mean() if len(c[3]) else np.nan)); far+=[(k,a[0],round(z(u),1),round(z(v),1))] if k!='feed' else []
print('  cells past two errors: y6 %d, y6n %d of %d: %s'%(sum(abs(x[2])>2 for x in far),sum(abs(x[3])>2 for x in far),len(far),[x for x in far if abs(x[2])>2 or abs(x[3])>2]))
t=was(H+'/../r24-07b2y3a/part5.py').read(); M=M0[~M0.bunt&M0.w.notna()].copy(); M=M.join(kinds(M0).K); RE=pd.read_pickle('/root/w/re645.pkl'); src=t[t.index('def least'):t.index('KM=[')]; exec(src)
print('\nII. NOT INPUTS. What an error costs over the out it lost, runs, MLB\'s run table for both (error) [by year] | the least an error gives, bases given | a season')
def line(n,p,g): v=p.cost; yy=v.groupby(p.y).mean(); print('  %-32s %.3f (%.3f) [%s] | %.3f %.3f (%.3f) | %.0f errors, %.0f runs'%(n,v.mean(),max(v.std()/len(v)**.5,yy.std()/len(yy)**.5),' '.join('%.2f'%q for q in yy),p.A.mean(),p.B.mean(),p.B.std()/len(p)**.5,sea(len(p),g),sea(v.sum(),g)))
PP={}
for n,d,g in [('MLB',M,GM)]+[(a,O[a][O[a].foul==0].copy(),len(G[a])) for a in A]:
    b=bM if n=='MLB' else base(d); e=d[d.K.notna()].copy(); e['occ']=e.occ.astype(int); e['o']=e.o.astype(int); e['g']=np.where(e.ball.eq('ground'),'g','a'); p=parts(e,b,0); p['K']=e.K.values; p['ah']=((e.b1>1) if n=='MLB' else e.K.eq('feed')|(e.K.isin(['wild','catch'])&(e.b>1))).values; p['run']=e.runs.values; PP[n]=p
    line(n,p,g); line(n+', batter\'s own',p[~p.ah],g); line(n+', a man ahead',p[p.ah],g); q=p.run.groupby(p.y).sum(); print('     runs scored on the error play itself a season %.0f'%sea(p.run.sum(),g))
for k in KIND: print('  by kind, %-8s '%k+' | '.join('%s %.3f'%(n,PP[n][PP[n].K==k].cost.mean()) for n in ('MLB','y6','joined3')))
for a in A: d=PP[a]; m=PP['MLB']; print('   the gap of %s to MLB %+.3f (%.3f)'%(a,d.cost.mean()-m.cost.mean(),np.hypot(d.cost.std()/len(d)**.5,m.cost.std()/len(m)**.5)))
print('\nIII. THE STEAL. MLB: 3,302 plays with a steal made a season, 159 errors on them (166 with the caught), 141 the catcher\'s')
for a in A:
    s=ST[a]; g=len(G[a]); b=s[s.k=='sb']; e=s[s.k=='sbe']; n=len(b); k2=e[e.b==2]; k3=e[e.b==3]; f=lambda d:[int((d.n==i).sum()) for i in (0,1,2)]
    print('  %-8s steals made %.0f a season (second %.0f, third %.0f); with a throw %.1f of 100; errors %.0f a season %s, of 100 steals %.2f, of 100 throws %.2f (lever %.2f); by who %s'%(a,sea(n,g),sea((b.b==2).sum(),g),sea((b.b==3).sum(),g),100*b.th.mean(),sea(len(e),g),[int(round(v)) for v in e.groupby('y').size()*2430/(g/4)],100*len(e)/n,100*len(e)/b.th.sum(),100*S0['p'],{p:round(sea(v,g),1) for p,v in e.pos.value_counts().items()}))
    print('       second, nobody on third: extra bases 0 1 2 %s; a man on third %s (of %d such steals); third %s; from first to third or home on it %.0f a season (MLB %.0f); runs on it %.0f'%(f(k2[k2.on3==0]),f(k2[k2.on3==1]),(b.on3==1).sum(),f(k3),sea((k2.n>=1).sum(),g),381*2430/GM,sea(e.sc.sum(),g)))
print('\nIV. RUNS, HITS a team-game, the earned share (the game\'s count\'s error and the four seasons\')')
for x,y in (('y6','joined3'),('y6f','joined3'),('y6n','joined3n'),('joined3','joined3n'),('y6','y6n')):
    a,b=G[x],G[y]; f=lambda c,d=2:(a[c].mean()/d-b[c].mean()/d,np.hypot(a[c].std()/d/len(a)**.5,b[c].std()/d/len(b)**.5)); sd=(a.groupby('y').r.mean()-b.groupby('y').r.mean()).std()/2/2; r,h=f('r'),f('h'); print('  %s less %s: runs %+.3f (%.3f; seasons %.3f) at %.3f; hits %+.3f (%.3f); earned share %.4f against %.4f'%(x,y,*r,sd,a.r.mean()/2,*h,a.er.sum()/a.r.sum(),b.er.sum()/b.r.sum()))
a=pd.concat([G['y6'],G['y6n']]); b=pd.concat([G['joined3'],G['joined3n']]); print('  both pairs together: runs %+.3f (%.3f), hits %+.3f'%(a.r.mean()/2-b.r.mean()/2,np.hypot(a.r.std()/len(a)**.5,b.r.std()/len(b)**.5)/2,(a.h.mean()-b.h.mean())/2))
