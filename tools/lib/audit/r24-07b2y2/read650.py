# 7b2y2 (650): the gates G1 to G10 and the read rows, both sides by who ended with the ball. Counts only, never a play's words.   python3 -W ignore read650.py DIR SEED .. > out/X.txt      (arms err and hbfw2 played by play650.sh; MLB's rows by 645's scripts, /root/w/g.pkl)
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2y')
from lib645 import *
from multiprocessing import Pool
D=sys.argv[1]; S=[int(x) for x in sys.argv[2:]]; P5=[1,3,4,5,6]; PO=['1B','2B','3B']
def one(j):
    a,s=j; g=-1; R=[]; n=0
    for l in open('%s/%s-%d.er'%(D,a,s)):
        x=json.loads(l)
        if x.get('k')=='levers': assert x['on']==(a=='err'),x; continue
        if x.get('k')=='game': g+=1; continue
        r=x['rn']; p=x.get('p') or [np.nan]*2; st=x.get('st') or [np.nan]*2
        R.append((s,g,x.get('k'),NP.get(x.get('pos')),x.get('id'),x.get('hands'),p[0],p[1],st[0],st[1],x.get('tb'),x.get('b'),x.get('d'),x.get('car'),x.get('m'),x.get('fo'),NP.get(x.get('cv')),x['o'],sum(1<<i for i in range(3) if x['on'][i]),x['code'],x['bb'],NP.get(x['fl']),x['ev'],x['la'],x['bt'],r[0],r[1],r[2],x['fc'],NP.get(x['er']),x['no'],x.get('lk')))
    d=pd.DataFrame(R,columns='y gm k0 pos id hands ix iy sx sy tb b d car m fo cv o occ code bb fl ev0 la bt r1 r2 r3 fc er no lk'.split()); d['arm']=a; return d,g+1
def se(k,n): p=k/max(n,1); return 1000*np.sqrt(max(p*(1-p),1e-9)/max(n,1))
if __name__=='__main__':
    J=[(a,s) for a in ('err','hbfw2') for s in S]
    with Pool(4) as p: W=p.map(one,J,1)
    N={a:{s:w[1] for (b,s),w in zip(J,W) if b==a} for a in ('err','hbfw2')}; O={a:pd.concat([w[0] for (b,_),w in zip(J,W) if b==a],ignore_index=True) for a in ('err','hbfw2')}; print('games',N)
    for d in O.values():
        d['E']=None; e=d.code.eq('E'); f=e&d.k0.eq('g')&d.b.isna(); t=e&d.k0.eq('g')&d.b.notna(); d.loc[f,'E']='F'; d.loc[t&(d.fl==d.pos),'E']='T'; d.loc[t&(d.fl!=d.pos),'E']='C'; d['low']=d.la<10; d['on1']=d.occ&1
        hit1=(d.b==1)&d.code.isin(['GO','DP'])&d.bt.eq(0); lead=np.select([d.b==2,d.b==3,d.b==4],[d.r1.eq(0),d.r2.eq(0),d.r3.eq(0)],False); d['made']=hit1|lead; d['thr']=d.k0.eq('g')&(d.car==0)&(d.made|d.E.isin(['T','C'])); d['ft']=np.hypot(d.ix-d.sx,d.iy-d.sy)
    g=pd.read_pickle('/root/w/g.pkl'); g['E1']=np.where(g.k.eq('first'),g.E,None); s_=g.ev.str.replace(r'[!?#]','',regex=True).str.split('/').str[0].str.split('.').str[0]; dfl=s_.str.match(r'^\d{3,}$'); g['en']=np.where(dfl,pd.to_numeric(s_.str[-2],errors='coerce'),g.pos)
    j=pd.read_pickle('/root/w/j645.pkl'); GO=[]
    def ours(d,m,num,per=1000):
        x=d[m]; k,n=num[m].sum(),len(x); q=[per*num[m&(d.y==s)].mean() for s in S]; return per*k/max(n,1),max(se(k,n)*per/1000,np.std(q,ddof=1)/len(q)**.5),q,int(k),n
    def gate(G,lab,mlb,sm,m,num,wid,per=1000,big=False):
        r=ours(O['err'],m(O['err']),num(O['err']),per); b=ours(O['hbfw2'],m(O['hbfw2']),num(O['hbfw2']),per); pr=2*np.hypot(r[1],sm); w=max(wid,pr) if big else pr if wid is None else wid; ok=abs(r[0]-mlb)<=w; GO.append((G,lab,ok))
        print('  %-3s %-22s | %6.1f | %4.1f | %6.1f (%.1f) | %6.1f to %.1f | %s | without %5.1f | [%d of %d]'%(G,lab,mlb,w,r[0],r[1],min(r[2]),max(r[2]),'pass' if ok else '**MISS**',b[0],r[3],r[4]))
    F=lambda d:d.E.eq('F'); T=lambda d:d.E.eq('T'); C=lambda d:d.E.eq('C'); had=lambda d:d.k0.isin(['g','k'])&d.low
    print('\nTHE GATES: row | MLB | within | ours (one error) | lowest to highest season | verdict | hbfw2')
    for p,m,s in zip(P5,(9.5,13.3,12.4,20.7,17.7),(.9,.8,.7,.8,2.0)): gate('G1',PN[p],m,s,lambda d,p=p:had(d)&(d.pos==p),F,2.5,big=True)
    B=[0,70,80,90,95,100,105,130]
    for a,b,m in zip(B,B[1:],(11.8,13.5,16.4,17.2,19.8,18.1,18.7)): gate('G2','%d to %d mph'%(a,b),m,1,lambda d,a=a,b=b:had(d)&(d.pos>=3)&(d.ev0>=a)&(d.ev0<b),F,3)
    x=O['err']; w=[ours(x,had(x)&(x.on1==v),F(x)) for v in (0,1)]; w0=[ours(O['hbfw2'],had(O['hbfw2'])&(O['hbfw2'].on1==v),F(O['hbfw2']))[0] for v in (0,1)]; q=np.array(w[1][2])-np.array(w[0][2]); v=w[1][0]-w[0][0]; GO.append(('G3','man on first',abs(v-5.1)<=2)); print('  G3  a man on first less none |  5.1 | 2 | %.1f (%.1f) [%.1f, %.1f] | %.1f to %.1f | %s | without %.1f'%(v,np.hypot(w[0][1],w[1][1]),w[1][0],w[0][0],q.min(),q.max(),'pass' if GO[-1][2] else '**MISS**',w0[1]-w0[0]))
    th=lambda b:lambda d:d.thr&(d.b==b)&d.low
    for p,m,s in zip(P5,(13.1,9.3,3.3,21.1,14.9),(1.3,1.2,.6,1.1,.8)): gate('G4',PN[p]+' to first',m,s,lambda d,p=p:th(1)(d)&(d.pos==p),T,3,big=True)
    L=[60,90,105,120,135,175]
    for a,b,m,wd in zip(L,L[1:],(2.0,8.2,12.3,16.6,26.7),(3,3,3,3,4)): gate('G5','%d to %d ft'%(a,b),m,1,lambda d,a=a,b=b:th(1)(d)&(d.pos>=4)&(d.d>=a)&(d.d<b),T,wd)
    for p,m,s in zip(P5,(66.6,43.3,9.9,8.7,8.6),(11.7,5.4,1.7,1.4,1.2)): gate('G6',PN[p]+' to second',m,s,lambda d,p=p:th(2)(d)&(d.pos==p),T,None)
    for p,m,s in ((1,11.5,3.3),(3,1.1,.1)): gate('G7','caught by '+PN[p]+' at first',m,s,lambda d,p=p:th(1)(d)&~d.E.eq('T')&(d.cv==p),C,None)
    sec=lambda d:d.bt>=2
    gate('G8','batter at 2nd, fumble',7,1,lambda d:F(d)&d.low,sec,4,100); gate('G8','batter at 2nd, to first',23,1,lambda d:T(d)&d.low&(d.b==1),sec,6,100)
    gate('G9','choices with an error',2.4,.1,lambda d:(d.la<9.5)&(d.bb!='bunt')&(d.on1==1)&(d.o<2),lambda d:d.fc.eq(1),1,100)
    for k,m,f in (('fumbles',675,F),('wild throws',447,T),('missed catches',87,C)):
        q=np.array([(f(x)&x.low&(x.y==s)).sum()*2430/N['err'][s] for s in S]); o=O['hbfw2']; ok=abs(q.mean()-m)<=.1*m; GO.append(('G10',k,ok)); print('  G10 %-22s | %d | %.0f | %.0f (%.0f) | %.0f to %.0f | %s | without %.0f'%(k,m,.1*m,q.mean(),max(q.std(ddof=1)/2,(q.mean()/len(S))**.5),q.min(),q.max(),'pass' if ok else '**MISS**',(f(o)&o.low).sum()*2430/sum(N['hbfw2'].values())))
    print('G1 to G10: %d of %d'%(sum(o for *_,o in GO),len(GO))+''.join('\n  MISS: %s %s'%(a,b) for a,b,o in GO if not o))
    # ---- what the counts hold
    f0=2430/7288; n0=2430/sum(N['err'].values()); print('\nWHAT THE COUNTS HOLD, a league-season (P C 1B 2B 3B SS)'); ct=lambda d,c,z:[int(round(z*(d[c]==p).sum())) for p in range(1,7)]
    print('  grounders had: MLB, first man to have it',ct(g,'pos',f0),' who ended with it',ct(g,'en',f0),' ours',ct(x[had(x)],'pos',n0),' of them knocked down',ct(x[x.k0.eq('k')&x.low],'pos',n0))
    for p in P5: q=g[g.en==p]; print('    fumbles by who ended with it, MLB %-2s %.1f'%(PN[p],1000*(q.k.eq('first')&q.E.eq('F')).mean()),end=';')
    print('\n  lost by who had it: '+'; '.join('%s MLB %s ours %s without %s'%(k,ct(g[g.E1==k],'pos',f0),ct(x[(x.E==k)&x.low],'pos',n0),ct(O['hbfw2'][(O['hbfw2'].E==k)&O['hbfw2'].low],'pos',n0)) for k in 'FTC'))
    print('  throws to first and second, ours',ct(x[th(1)(x)],'pos',n0),ct(x[th(2)(x)],'pos',n0),' MLB',ct(g[(g.tb==1)&(g.tt==g.pos)],'pos',f0),ct(g[(g.tb==2)&(g.tt==g.pos)],'pos',f0))
    print('  length to first, ft (10 50 90): '+'; '.join('%s MLB %s ours %s'%(PN[p],np.quantile(j[(j.pos==p)&~j.air&j.d1.notna()&~j.hit.astype(bool)].d1,[.1,.5,.9]).round().tolist(),np.quantile(x[th(1)(x)&(x.pos==p)].d,[.1,.5,.9]).round().tolist()) for p in (4,5,6)))
    print('  Hands, the mean over grounders had',{PN[p]:round(x[had(x)&(x.pos==p)].hands.mean(),3) for p in P5})
    print('  la 10 and up on a grounder play (in no gate): F %d T %d C %d a season'%tuple(round(((x.E==k)&~x.low).sum()*n0) for k in 'FTC'))
    # ---- who cancels
    print('\nEXPECTED LOST A SEASON at MLB\'s cell on our chances, less ours: fumbles by who and speed (ours less MLB of 1,000)'); 
    for p in (1,3,4,5,6): print('   %-2s '%PN[p]+'  '.join('%d-%d: %+.1f'%(a,b,1000*(F(x)[had(x)&(x.pos==p)&(x.ev0>=a)&(x.ev0<b)].mean()-(g[(g.pos==p)&(g.ev0>=a)&(g.ev0<b)].pipe(lambda q:(q.k.eq('first')&q.E.eq('F')).mean())))) for a,b in ((0,80),(80,95),(95,130))))
    ja=j[(~j.air)&j.pos.between(4,6)].merge(g[['game_pk','at_bat_number','tb','tt']],on=['game_pk','at_bat_number'],suffixes=('','_g')); ja=ja[ja.tb.eq(1)&~ja.hit.astype(bool)&ja.k.fillna('').ne('hit')]; ja['e']=ja.k.eq('first'); ja['t']=ja.e&ja.E.eq('T'); gg=g[g.pos.between(4,6)&g.tb.eq(1)&(g.tt==g.pos)]; we={(p,e):(gg[(gg.pos==p)].k.eq('first')==e).sum()/max(1,((ja.pos==p)&(ja.e==e)).sum()) for p in (4,5,6) for e in (True,False)}; ja['w']=[we[k] for k in zip(ja.pos,ja.e)]
    print('   wild throws to first by who and length, of 1,000: MLB, ours'); 
    for p in (4,5,6): print('   %-2s '%PN[p]+'  '.join('%d-%d: %.1f, %.1f'%(a,b,1000*np.average(ja.t[(ja.pos==p)&(ja.d1>=a)&(ja.d1<b)],weights=ja.w[(ja.pos==p)&(ja.d1>=a)&(ja.d1<b)]),1000*T(x)[th(1)(x)&(x.pos==p)&(x.d>=a)&(x.d<b)].mean()) for a,b in ((0,90),(90,115),(115,135),(135,175)) if ((ja.pos==p)&(ja.d1>=a)&(ja.d1<b)).sum()>200 and (th(1)(x)&(x.pos==p)&(x.d>=a)&(x.d<b)).sum()>200))
    # ---- between fielders
    print('\nBETWEEN FIELDERS (100 chances a season or more), of 1,000: fumbles, wild throws at the 10th 50th 90th; how the two go together')
    for lab,d,idc in (('MLB',g.assign(F=g.k.eq('first')&g.E.eq('F'),T=g.k.eq('first')&g.E.eq('T')&(g.by==g.pos)),'fid'),('ours',x[had(x)].assign(F=F(x),T=T(x)),'id')):
        d=d[d.pos.between(3,6)]; q=d.groupby(['y',idc,'pos']).agg(n=('F','size'),F=('F','mean'),T=('T','mean')); q=q[q.n>=100]; z=q-q.groupby('pos').transform('mean'); print('   %-4s %d fielder-seasons: fumbles %s, wild throws %s; r %+.2f'%(lab,len(q),(1000*q.F.quantile([.1,.5,.9])).round(1).tolist(),(1000*q['T'].quantile([.1,.5,.9])).round(1).tolist(),np.corrcoef(z.F,z['T'])[0,1]))
    # ---- six outcomes, a man on first under two out
    def six(d): q=d[(d.la<9.5)&(d.bb!='bunt')&(d.on1==1)&(d.o<2)]; e=q.code.eq('E'); lead=q[['r1','r2','r3']].eq(0).any(axis=1); hb=q.code.isin(['1B','2B','3B']); return [100*v.mean() for v in (q.code.eq('DP')|(q.no>=2),lead&(q.bt>0),~lead&(q.bt==0),hb&~lead,e&(q.fc==0),e&(q.fc==1))]
    print('\nOF 100 CHANCES (man on first, under two out): double play, a runner only, the batter only, hit, error, choice with an error: MLB 31.7 21.3 15.5 28.4 .7 2.4'); [print('   %-6s '%a+' '.join('%.1f'%v for v in six(d))+'   seasons, runner only '+' '.join('%.1f'%six(d[d.y==s])[1] for s in S)) for a,d in O.items()]
    # ---- cost
    RE=pd.read_pickle('/root/w/re645.pkl'); print('\nWHAT THEY COST, runs a season (against the same bases and outs with the ball turned into an out; 645\'s run table)')
    for a,d in O.items():
        d=d[d.k0.eq('g')&d.low].copy(); r=d[['r1','r2','r3']].astype(float).values; bt=d.bt.astype(float).values; runs=(r==4).sum(1)+(bt==4); o2=d.o.values+d.no.values; oc=sum(((r==i).any(1)|(bt==i))*(1<<(i-1)) for i in (1,2,3)); ov=o2>=3; d['w']=np.where(ov,0,runs)+RE[np.where(ov,0,oc).astype(int),np.clip(o2,0,3)]-RE[d.occ.values,d.o.values]; b0=d[(d.no>0)&d.E.isna()].groupby(['occ','o']).w.mean(); n=2430/sum(N[a].values()); s=[]
        for k in 'FTC': q=d[d.E==k]; v=q.w.values-b0.reindex(pd.MultiIndex.from_arrays([q.occ,q.o])).values; s.append('%s %.2f a play, %.0f'%(k,v.mean() if len(v) else 0,v.sum()*n))
        print('   %-6s '%a+'; '.join(s))
    print('   MLB    F .81 a play, T .85, C .86 (645)')
    e=O['err']; print('\nWHERE THEY END (of 100): batter 1 2 3; man on first one two three; man on second stays one two'); 
    for lab,m in (('fumble',F(e)),('to first',T(e)&(e.b==1)),('to second',T(e)&(e.b==2)),('missed at first',C(e)&(e.b==1))): q=e[m&e.low]; u=q[(q.occ&1)>0]; v=q[(q.occ&2)>0]; print('   %-16s %s %s %s [%d]'%(lab,[round(100*(q.bt==i).mean()) for i in (1,2,3)],[round(100*(u.r1==i).mean()) for i in (2,3,4)],[round(100*(v.r2==i).mean()) for i in (2,3,4)],len(q)))
    q=e.lk.dropna(); h=O['hbfw2'].lk.dropna(); print('\nOWED: a runner already stealing third on a grounder, looked at by BALL.second\'s rule: with the lever %d of %d, hbfw2 %d of %d (four seasons)'%(q.sum(),len(q),h.sum(),len(h)))
