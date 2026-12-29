# 7b2r8 (614): every gate and every read row of the runner's verdict, once a folder of seasons is played.   python3 -W ignore read614.py DIR ARM BASE REF SEED .. > out/read.txt     (after r24-07b2f/fetch.sh bip, r24-07b2r/mlb.py; BASE or REF may be -)
# The gates' readers are the ones they were set with: r24-07b2q2/gates.py's table R and t(), sea75.py, gb.py, lib623.ours, r24-07b2r5q/outs.py's errors. Ours a season; error = the larger of the seasons' own and counting's, over the root of the seasons.
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); D,ARM,BASE,REF=sys.argv[1:5]; S=[int(x) for x in sys.argv[5:]]; N=len(S); os.environ['DIR']=D; sys.argv=sys.argv[:1]
sys.path[:0]=[H,H+'/../r24-07b2q2',H+'/../r24-07b2r',H+'/../r24-07b2r5',H+'/../r24-07b2q']
import re,json,numpy as np,pandas as pd,glob; from multiprocessing import Pool
import sea75,both,lib623,gb,infield614
src=open(H+'/../r24-07b2q2/gates.py').read(); exec(re.search(r'(?ms)^u=lambda.*?(?=^def t\()',src).group(0)); exec(re.search(r'(?m)^def t\(.*$',src).group(0))
g={}; exec(open(gb.__file__).read().replace('/root/w/r628',D).split("if __name__")[0],g); our=g['our']; read=g['read']
A=[ARM]+[a for a in (BASE,REF) if a!='-']; MT=('MTL','MON')
def one(j):
    a,s=j; a,s,n,T,d=our(j); e=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda c:c in('events','bat_score','post_bat_score','game_pk'),low_memory=False) for f in glob.glob('%s/%s-%d/*.gz'%(D,a,s))])
    T['errors']=(e.events=='field_error').sum()/n; T['runs']=(e.post_bat_score-e.bat_score).sum()/n
    for c in ('double','triple','sac_fly'): T[c]=(e.events==c).sum()/n
    w=m=0
    for l in open('%s/%s-%d.ev'%(D,a,s)):
        if l.startswith('{"k":"g"'): q=json.loads(l); m+=2; w+=sum(x['e'] in ('wp','pb') for x in q['log'])
    T['wild']=w/m; r=read(d,2*d.game_pk.nunique()); low=d[(d.launch_angle<9.5)&d.on_1b.notna()&(d.outs_when_up<2)]; c={'chances '+k:(low.who==k).sum() if k!='all' else len(low) for k in ('all','1','12','13','123')}
    for k in ('all','1','12','13','123'): x=low if k=='all' else low[low.who==k]; T[('all' if k=='all' else 'on '+k)+': error']=100*(x.events=='field_error').mean()
    b=pd.DataFrame(np.fromfile('%s/%s-%d.gb'%(D,a,s),'f4').reshape(-1,42).astype('f8'),columns=lib623.C); h=b[b.choice==4]; f=h[h.occ==7]; T['home throws']=len(f); T['home throws, .12 s or less']=(f.m4<=.12).sum(); T['home throws, not forced']=len(h)-len(f); T['the same, .12 s or less']=(h.m4<=.12).sum()-(f.m4<=.12).sum()
    return a,s,{**T,**r,**c}
er=lambda p,n:100*np.sqrt(max(p*(1-p),1e-9)/max(1,n))
def seas(a): return [(x:=X[a][X[a].seed==s]) for s in S]
K13=[('air, under two out',lambda d:(d.outs<2)&(d.la>=10)),('ground, under two out',lambda d:(d.outs<2)&(d.la<10)),('two out',lambda d:d.outs==2)]
if __name__=='__main__':
    J=[(a,s) for a in A for s in S]
    with Pool(4) as p: W=p.map(one,J,1); Q=dict(zip(J,p.map(sea75.our,J,1)))
    r={(a,s):d for a,s,d in W}; X={a:both.ours(a,S,D) for a in A}; M=both.mlb(); F={a:lib623.ours(a,S,D) for a in A}; cnt={}
    for a in A:
        for s in S:
            x=F[a][F[a].seed==s]
            for w,b in (('12',3),('123',3),('123',4),('13',4)): y=x[x.who==w]; n_='first out at %s, on %s'%({3:'third',4:'home'}[b],w); r[a,s][n_]=100*(y['first']==b).mean(); cnt[a,n_]=cnt.get((a,n_),0)+len(y)
            d=X[a][X[a].seed==s]
            for n,k,f,m,w,out in R: r[a,s][n]=t(d,k,f,out)[0]; cnt[a,n]=t(X[a],k,f,out)[1]
            q=Q[a,s].reset_index(drop=True); q=q[~q.home_team.isin(MT)].assign(sp=q.spray.abs()); T=sea75.tab(q,1)
            for n,(i,j) in (('B7 gaps',(1,1)),('B7 center',(1,2)),('B8 gaps',(0,1)),('B8 center',(0,2))): r[a,s][n]=T[4*i+j,0]; cnt[a,n]=cnt.get((a,n),0)+T[4*i+j,1]/1000+T[4*i+j,2]/1000
        for k in ('all','1','12','13','123'):
            for z in ('double plays','runner only','batter only','hits'): cnt[a,('all' if k=='all' else 'on '+k)+': '+z]=sum(r[a,s]['chances '+k] for s in S)
    v=lambda a,n:np.array([r[a,s][n] for s in S],float)
    def e(a,n): x=v(a,n); p=x.mean()/100; c=cnt.get((a,n)); return max(x.std(ddof=1)/N**.5,er(p,c) if c and 0<p<1 and n!='infield' else 0)
    for a in A:
        for s in S:
            for i,(n,f) in enumerate(K13): z=X[a][(X[a].seed==s)&(X[a].kind=='s13')]; z=z[f(z)]; r[a,s]['K%d out'%i],r[a,s]['K%d tried'%i]=z.out.sum(),z.tried.sum()
    GO=[]
    def out(n,m,w,a=ARM): x=v(a,n).mean(); ok=abs(x-m)<=w; GO.append((n,ok)); return x,e(a,n),(w-abs(x-m))/max(e(a,n),1e-9),'pass' if ok else '**MISS**'
    print('arm %s, seeds %s; base %s, reference %s'%(ARM,' '.join(map(str,S)),BASE,REF)); print('\nTHE GATES. row | MLB | within | ours (error) | room, errors | | by season')
    P=lambda n,m,w,l=None: (lambda o:print('  %-34s | %5.1f | %s | %5.1f (%.1f) | %4.1f | %s | %s'%(l or n,m,w,*o,' '.join('%.1f'%x for x in v(ARM,n)))))(out(n,m,w))
    for n,k,f,m,w,o in R:
        if m is not None: P(n,m,w)
    for n,m,w in (('B7 gaps',19.,5),('B7 center',15.,5),('B8 gaps',3.,3),('B8 center',2.,3)): P(n,m,w)
    def kind(d,f): d=d[(d.kind=='s13')&f(d)]; T=d.tried.sum(); p=d.out.sum()/T; return 100*p,er(p,T),int(d.out.sum()),int(T),100*d.tried.mean(),d
    for i,(n,f) in enumerate(K13):
        m=kind(M,f); o=kind(X[ARM],f); y=[kind(X[ARM][X[ARM].seed==s],f)[0] for s in S]; ee=max(o[1],np.std(y,ddof=1)/N**.5); z=abs(o[0]-m[0])/np.hypot(ee,m[1]); ok=z<=2
        if i: GO.append(('outs of tries, first to third, '+n,ok))
        print('  %-34s | %.1f (%.1f) [%d of %d] | two errors | %.1f (%.1f) [%d of %d] | %.1f errors off | %s | %s'%('outs of tries, '+n,m[0],m[1],m[2],m[3],o[0],ee,o[2],o[3],z,('pass' if ok else '**MISS**') if i else 'READ, not gated',' '.join('%.1f'%q for q in y)))
    for n,m,w in (('first out at third, on 12',6.5,6),('first out at third, on 123',3.7,6),('first out at home, on 123',23.3,6),('on 12: double plays',32.3,5),('on 123: double plays',27.2,5),('on 1: double plays',32.6,3),('all: runner only',21.3,5)): P(n,m,w)
    h=v(ARM,'home throws, .12 s or less').sum(); GO.append(('no throw home with .12 s or less',h==0)); print('  throws home, bases full: %d, with .12 s or less %d: %s   (not forced: %d, %d)'%(v(ARM,'home throws').sum(),h,'pass' if h==0 else '**MISS**',v(ARM,'home throws, not forced').sum(),v(ARM,'the same, .12 s or less').sum()))
    pr=lambda n,b:(lambda z:(z.mean(),z.std(ddof=1)/N**.5))(v(ARM,n)-v(b,n))
    if BASE!='-':
        d,x=pr('on 123: hits',BASE); ok=d<=2*x; GO.append(('hits with the bases full, not above the base',ok)); print('  hits, bases full: %.1f, base %.1f: %+.1f (%.1f): %s'%(v(ARM,'on 123: hits').mean(),v(BASE,'on 123: hits').mean(),d,x,'pass' if ok else '**MISS**'))
        d,x=pr('infield',BASE); ok=abs(d)<=3; GO.append(('infield hits, less the base',ok)); print('  infield hits of 1,000 low balls: %.1f, base %.1f: %+.1f (%.1f), within 3: %s'%(v(ARM,'infield').mean(),v(BASE,'infield').mean(),d,x,'pass' if ok else '**MISS**'))
        d,x=pr('errors',BASE); ok=abs(d)<=.01; GO.append(('errors a team-game, less the base',ok)); print('  errors a team-game: %.4f, base %.4f: %+.4f (%.4f): %s'%(v(ARM,'errors').mean(),v(BASE,'errors').mean(),d,x,'pass' if ok else '**MISS**'))
    print('GATES: %d of %d'%(sum(b for _,b in GO),len(GO))+''.join('\n  MISS: '+n for n,b in GO if not b))
    print('\nREAD, NOT GATED'); al=[('MLB',M),('MLB 2024',M[M.y==2024]),('MLB 2025',M[M.y==2025]),('MLB 2026',M[M.y==2026])]+[(a,X[a]) for a in A]
    kk=lambda d,f:(lambda o:'%5.1f, %4.1f (%.1f) [%d]'%(o[4],o[0],o[1],o[2]))(kind(d,f)); print('first to third on a single: tries of 100, outs of 100 tries (error) [outs]: '+' | '.join(n for n,_ in al)); au=K13[0][1]; gu=K13[1][1]; SP=np.quantile(M[M.kind=='s13'].v.dropna(),[.2,.4,.6,.8]); af=lambda f:lambda d:au(d)&f(d)
    L=[(n,f) for n,f in K13]+[('air u2, '+l,af(lambda d,p=p:d.pos==p)) for p,l in ((7,'left'),(8,'center'),(9,'right'))]+[('air u2, left, had '+l,af(lambda d,a=a,b=b:(d.pos==7)&(d.far>=a)&(d.far<b))) for l,a,b in (('under 220 ft',0,220),('220 to 260',220,260),('260 to 300',260,300),('300 up',300,999))]
    L+=[('ground u2, '+l,lambda d,p=p:gu(d)&(d.pos==p)) for p,l in ((7,'left'),(8,'center'),(9,'right'))]
    for m_,c in (('air u2',au),('all',lambda d:d.outs>=0)): L+=[(m_+', '+l,lambda d,c=c,a=a,b=b:c(d)&(d.v>=a)&(d.v<b)) for l,a,b in (('under 27 ft/s',0,27),('27 to 28.3',27,28.3),('28.3 up',28.3,99))]+[(m_+', speed fifth %d'%(i+1),lambda d,c=c,i=i:c(d)&d.v.notna()&(np.searchsorted(SP,d.v.values)==i)) for i in range(5)]
    for n,f in L: print('  %-28s '%n+' | '.join(kk(d,f) for _,d in al))
    print('second to home and first to home on a double: tries of 100, outs of 100 tries')
    for k in ('s2h','d1h','f3h','f2t'): print('  %-28s '%both.KN[k]+' | '.join('%5.1f, %4.1f [%d]'%(100*x.tried.mean(),100*x.out.sum()/x.tried.sum(),x.out.sum()) for x in (d[d.kind==k] for _,d in al)))
    print('open: second to third on a fly, one out, tries: '+' | '.join('%5.1f'%(100*x.tried.mean()) for x in (d[(d.kind=='f2t')&(d.outs==1)] for _,d in al)))
    ML={'all: double plays':31.66,'all: runner only':23.69,'all: batter only':15.49,'all: hits':28.44,'on 1: double plays':32.61,'on 1: runner only':21.76,'on 1: batter only':16.,'on 1: hits':28.88,'on 12: double plays':32.27,'on 12: runner only':24.87,'on 12: batter only':15.57,'on 12: hits':26.65,'on 13: double plays':26.64,'on 13: runner only':30.23,'on 13: batter only':14.06,'on 13: hits':28.29,'on 123: double plays':27.20,'on 123: runner only':30.07,'on 123: batter only':12.33,'on 123: hits':29.78,'first out at home, on 13':9.8}   # r24-07b2q2/out/gb.txt; 639
    print('low balls with a force, of 100 chances: MLB | '+' | '.join('%s (error)'%a for a in A)+' | '+' | '.join('less %s (error of the pair)'%a for a in A[1:]))
    for n,m in ML.items(): print('  %-28s %5.1f | '%(n,m)+' | '.join('%5.1f (%.1f)'%(v(a,n).mean(),e(a,n)) for a in A)+' | '+' | '.join('%+.1f (%.1f)'%pr(n,a) for a in A[1:]))
    q=pd.read_pickle('/root/w9/m.pkl'); q=q[(q.home_team!='COL')&~q.bunt&(q.la<9.5)&(q.outs<2)&q.on_1b.notna()].drop_duplicates('ab'); ce=q.events.eq('fielders_choice')&q.err; q['w']=np.where(q.events.isin(gb.DP),'double play',np.where(ce,'choice with an error',np.where(q.events.isin(gb.FO),'runner only',np.where(q.events=='field_out','batter only',np.where(q.events.isin(gb.HT),'hit',np.where(q.events=='field_error','error','else'))))))
    print('what each chance came to, of 100 (double play; a runner only, like for like; the batter only; hit; error; choice with an error): MLB | '+' | '.join(A))
    for k,o in (('all',None),('1',1),('12',3),('13',5),('123',7)):
        x=q if o is None else q[q.occ==o]; n=('all' if k=='all' else 'on '+k)+': '; print('  %-6s %5d | '%(k,len(x))+' '.join('%5.1f'%(100*(x.w==c).mean()) for c in ('double play','runner only','batter only','hit','error','choice with an error'))+' | '+' | '.join(' '.join('%5.1f'%v(a,n+c).mean() for c in ('double plays','runner only','batter only','hits','error'))+'     -' for a in A))
    print('kept for older tables: a runner only against 23.7 as 628a wrote it: %+.1f; first outs against 6.2, 3.6, 22.3: %s'%(v(ARM,'all: runner only').mean()-23.7,' '.join('%+.1f'%(v(ARM,n).mean()-m) for n,m in (('first out at third, on 12',6.2),('first out at third, on 123',3.6),('first out at home, on 123',22.3)))))
    m=infield614.mlb(); y=[infield614.rows(m[m.game_year==q]) for q in (2024,2025,2026)]; mr=infield614.rows(m)
    with Pool(4) as p: z=p.starmap(infield614.ours,[(ARM,s,D) for s in S]+([(BASE,s,D) for s in S] if BASE!='-' else []))
    z=[infield614.rows(d) for d in z]; print('INFIELD HITS of 1,000 low balls, an infielder ended with it (by who: of 1,000 of all; by speed: of 1,000 in the band): MLB (2024 2025 2026) | %s (error) | base%s'%(ARM,''))
    for k in mr: o=np.array([q[k] for q in z[:N]]); print('  %-16s %6.1f (%s) | %6.1f (%.1f) | %s'%(k,mr[k],' '.join('%.1f'%q[k] for q in y),o.mean(),o.std(ddof=1)/N**.5,'%.1f'%np.mean([q[k] for q in z[N:]]) if len(z)>N else '-'))
    print('  as 628a wrote it: MLB 69.0 (an infielder touched it first), ours %.1f; MLB\'s off an infielder and had by an outfielder %.1f of 1,000'%(v(ARM,'infield').mean(),1000*m.past.mean()))
    if os.path.exists('%s/%s-%d.past'%(D,ARM,S[0])):
        q=[json.load(open('%s/%s-%d.past'%(D,ARM,s))) for s in S]; n=sum(x['low'] for x in q); b={}
        for x in q:
            for k,c in x['by'].items(): b[k]=b.get(k,0)+c
        print('  ours by an infielder\'s glove: %.1f of 1,000; a single an outfielder had %.1f; doubles and triples %.1f; the rest had by another infielder %.1f'%(1000*sum(x['past'] for x in q)/n,*(1000*sum(c for k,c in b.items() if f(k))/n for f in (lambda k:k.endswith('1B outfielder'),lambda k:k.endswith('outfielder') and ' 1B ' not in k,lambda k:k.endswith('infielder')))))
    print('a team-game: '+' | '.join('%s (error)'%a for a in A)+' | '+' | '.join('less '+a for a in A[1:]))
    for n in ('runs','single','double','triple','dp','sac_fly','errors','wild'): print('  %-10s '%n+' | '.join('%.4f (%.4f)'%(v(a,n).mean(),v(a,n).std(ddof=1)/N**.5) for a in A)+' | '+' | '.join('%+.4f (%.4f)'%pr(n,a) for a in A[1:]))
    if len(A)>1: print('the gated rows, less the other arms (error of the pair): '+'; '.join('%s '%n+' '.join('%+.1f (%.1f)'%pr(n,a) for a in A[1:]) for n,k,f,m,w,o in R if m is not None))
    if os.environ.get('SAVE'): pd.DataFrame({'%s-%d'%k:d for k,d in r.items()}).to_json(os.environ['SAVE'])
