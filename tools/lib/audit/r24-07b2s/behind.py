# 7b2s parts 2 and 3: what a low ball with a man on first comes to when he is going and when he isn't, and what that share does to our row.   python3 -I -W ignore behind.py > out/behind.txt      (after pitches.py, ../r24-07b2r/mlb.py)
#   A chance and its outcomes are 614's lines (../r24-07b2r8/read614.py, the q frame), word for word. The going mark is Retrosheet's, on the pitch put in play. Writes /root/w/s/c.pkl for left.py.
import pandas as pd,numpy as np,glob,importlib.util as iu,os
H=os.path.dirname(os.path.abspath(__file__)); s=iu.spec_from_file_location('m',H+'/../r24-07b2w/mlb638.py'); m=iu.module_from_spec(s); s.loader.exec_module(m)
DP=['grounded_into_double_play','double_play','triple_play']; 
import ast; src=open(H+'/../r24-07b2q/gb.py').read(); G={}
for n in ast.parse(src).body:
    if isinstance(n,ast.Assign):
        try: exec(compile(ast.Module([n],[]),'gb','exec'),G)
        except Exception: pass
DP,FO,HT=G['DP'],G['FO'],G['HT']; O=['double play','runner only','batter only','hit','error','choice with an error','else']; rng=np.random.default_rng(2)
def join():   # the k-th ball in play of a half is the k-th in both, kept where bases and outs agree (../r24-07b2z/chances.py)
    C='game_pk game_date home_team at_bat_number inning inning_topbot on_1b on_2b on_3b outs_when_up events game_type'.split()
    b=pd.concat([pd.read_csv(f,usecols=C,encoding='utf-8-sig',low_memory=False) for f in glob.glob('/root/w/bip/bip-*.csv')]).drop_duplicates(['game_pk','at_bat_number']); b=b[(b.game_type=='R')&(b.events!='catcher_interf')].sort_values(['game_pk','at_bat_number'])
    b['h']=(b.inning_topbot=='Bot')*1; b['occ']=b.on_1b.notna()*1+b.on_2b.notna()*2+b.on_3b.notna()*4; b['k']=b.groupby(['game_pk','inning','h']).cumcount()
    W=pd.read_pickle('/root/w/who.pkl'); e=W.ev.str.replace(r'[!?#]','',regex=True); W['e']=e; W['row']=np.arange(len(W)); W['home']=W.home.map(lambda t:m.TEAM.get(t,t))
    R=W[e.str.match(r'(?:\d|FC|E\d|S(?!B)|D(?!I)|T|H(?!P))')&~e.str.match(r'FLE|\d*E\d/TH$')].copy(); R['date']=R.gid.str[3:7]+'-'+R.gid.str[7:9]+'-'+R.gid.str[9:11]; R['k']=R.groupby(['gid','inn','h']).cumcount()
    S={g:x.set_index(['inning','h','k'])[['occ','outs_when_up','at_bat_number']] for g,x in b.groupby('game_pk')}; D=b.drop_duplicates('game_pk').groupby(['game_date','home_team']).game_pk.apply(list).to_dict(); out=[]
    for g,x in R.groupby('gid'):
        y=x.rename(columns={'inn':'inning'}).set_index(['inning','h','k'])[['occ','outs','row','pit','e']]; best=None
        for q in D.get((x.date.iloc[0],x.home.iloc[0]),[]):
            j=S[q].join(y,how='inner',rsuffix='_r'); a=(j.occ==j.occ_r)&(j.outs_when_up==j.outs)
            if best is None or a.mean()>best[0]: best=(a.mean(),q,j[a])
        if best is None or best[0]<.5: continue
        out.append(pd.DataFrame(dict(ab=best[1]*1000+best[2].at_bat_number,pit=best[2].pit,e=best[2].e)))
    return pd.concat(out)
def adj(c,z,f):   # outcomes of chances like these with nobody going: a straight-line fit on those, bands of everything seen before the play
    X=lambda d:np.column_stack([np.ones(len(d))]+[(d[k]==v).values*1. for k,vs in LV.items() for v in vs[1:]]); g0,g1=c[f&(c.go==0)],c[f&(c.go==1)]; LV={k:sorted(c[k].unique()) for k in ('occ','outs','evb','dirb','vb','rb','lab')}
    B=np.linalg.lstsq(X(g0),z[f&(c.go==0)].values,rcond=None)[0]; return z[f&(c.go==1)].values-X(g1)@B,g1
def boot(v,g):   # mean and error, games drawn again
    v=np.asarray(v,float); d=pd.DataFrame(v).groupby(np.asarray(g)); S,N=d.sum().values,d.size().values; i=rng.integers(0,len(N),(400,len(N))); return v.mean(0),(S[i].sum(1)/N[i].sum(1)[:,None]).std(0)
if __name__=='__main__':
    q=pd.read_pickle('/root/w9/m.pkl'); run=q[q.frm==1].set_index('ab').v.rename('rv'); q=q[(q.home_team!='COL')&~q.bunt&(q.la<9.5)&(q.outs<2)&q.on_1b.notna()].drop_duplicates('ab'); ce=q.events.eq('fielders_choice')&q.err; q['w']=np.where(q.events.isin(DP),'double play',np.where(ce,'choice with an error',np.where(q.events.isin(FO),'runner only',np.where(q.events=='field_out','batter only',np.where(q.events.isin(HT),'hit',np.where(q.events=='field_error','error','else'))))))
    j=join(); j.to_pickle('/root/w/s/j.pkl'); n=len(q); c=q.merge(j,on='ab',how='left'); print('chances',n,'(614 had 29,301); not joined',int(c.pit.isna().sum())); c=c[c.pit.notna()].join(run,on='ab').reset_index(drop=True)
    c['go']=c.pit.str.contains(r'>[*]?[XY]$')*1; c['full']=False
    V=pd.concat([pd.read_csv('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig').assign(y=y) for y in (2024,2025,2026)])[['player_id','y','sprint_speed']].drop_duplicates(['player_id','y']).rename(columns={'player_id':'batter','sprint_speed':'bv'}); c=c.merge(V,on=['batter','y'],how='left')
    P=pd.read_pickle('/root/w/s/p.pkl'); f=P[P.res=='play'].drop_duplicates('row'); 
    # the count at the ball in play, from the string itself
    import sys; sys.path.insert(0,H); from pitches import walk
    L=[walk('',t)[-1] for t in c.pit]; c['balls'],c['strikes']=[x[0] for x in L],[x[1] for x in L]; c['full']=(c.balls==3)&(c.strikes==2)
    c['evb']=np.digitize(c.ev.fillna(85),[60,70,80,87,93,98,103]); c['dirb']=np.digitize(c.p.fillna(0),[-30,-18,-6,6,18,30]); c['vb']=np.digitize(c.bv.fillna(27.4),[26.2,27.2,28.2]); c['rb']=np.digitize(c.rv.fillna(27.4),[26.2,27.2,28.2]); c['lab']=np.digitize(c.la,[-30,-15,-5,2]); c.to_pickle('/root/w/s/c.pkl')
    Z=pd.DataFrame({o:(c.w==o)*100. for o in O}); fm=lambda a,b:' '.join('%5.1f (%.1f)'%(x,y) for x,y in zip(a,b)); GR=[('all',c.occ>0),('first alone',c.occ==1),('first and second',c.occ==3),('first and third',c.occ==5),('full',c.occ==7)]
    print('\nSHARE GOING of 100 chances (error) [going]:',' | '.join('%s %.2f (%.2f) [%d]'%(n,*[x[0] for x in boot(100*c[f][['go']].values,c[f].game_pk)],c[f].go.sum()) for n,f in GR),'| by year',' '.join('%.1f'%(100*g.go.mean()) for _,g in c.groupby('y')),'| full counts among the going, of 100: %.1f'%(100*c[c.go==1].full.mean()))
    print('\nWHAT A CHANCE CAME TO, of 100 (error): '+'; '.join(O))
    CUT=GR[:4]+[('all, 2024',c.y==2024),('all, 2025',c.y==2025),('all, 2026',c.y==2026),('all, 0 out',c.outs==0),('all, 1 out',c.outs==1),('all, full count',c.full),('all, not a full count',~c.full),('all, had by third or short',c.pos.isin([5,6])),('all, second or first',c.pos.isin([3,4])),('all, pitcher or catcher',c.pos.isin([1,2]))]
    R={}
    for n,f in CUT:
        for g,t in ((0,'not going'),(1,'going')): x=f&(c.go==g); a=boot(Z[x].values,c[x].game_pk); R[n,g]=a; print('  %-26s %-9s %5d | %s'%(n,t,x.sum(),fm(*a)))
        r,g1=adj(c,Z,f); a=boot(r,g1.game_pk); R[n,'d']=a; print('  %-26s like for like, going less not  | %s'%('',' '.join('%+5.1f (%.1f)'%x for x in zip(*a))))
    # part 3
    OU={1:[30.8,26.6,11.7,29.3,1.5,0,.1],3:[33.0,27.7,11.1,26.8,1.4,0,0],5:[31.1,27.6,12.7,27.0,1.6,0,0],7:[27.6,32.5,10.4,27.6,1.9,0,0]}   # hbfw, 585 to 590 (../r24-07b2r8/out/read.txt)
    w={o:(c.occ==o).mean() for o in OU}; sh={o:c[c.occ==o].go.mean() for o in OU}; ours=lambda F:sum(w[o]*np.array(F(o)) for o in OU); mlb=lambda x:Z[x].mean().values
    print('\nPART 3. Of 100 chances: '+'; '.join(O[:6])+'\n  men on weighted by MLB\'s shares:',{k:round(100*v,1) for k,v in w.items()})
    ln=lambda n,v,b=None:print('  %-66s %s'%(n,' '.join('%5.1f'%x for x in v[:6])+('   moves: '+' '.join('%+.2f'%x for x in (v-b)[:6]) if b is not None else '')))
    dA,d1=R['all','d'][0],R['first alone','d'][0]
    for n,OS in (('first alone',[1]),('all',[1,3,5,7])):
        W=sum(w[o] for o in OS); U=sum(w[o]*np.array(OU[o]) for o in OS)/W; f=c.occ.isin(OS); print(' '+n); ln('ours as played',U); ln('MLB, all',mlb(f)); ln('MLB, not going',mlb(f&(c.go==0))); ln('MLB: what going does to its own row (all less not going)',mlb(f)-mlb(f&(c.go==0)))
        def mix(k,G=None):   # k: the share times this
            v=0
            for o in OS: u=np.array(OU[o]); a=min(1,k*sh[o]); g=R['all',1][0] if o not in (1,5) else R[{1:'first alone',5:'first and third'}[o],1][0]; v=v+w[o]*((u*(1-a)+g*a) if G is None else u+a*G)
            return v/W
        ln('(a) ours, MLB\'s share going to MLB\'s going outcomes',mix(1),U); ln('(b) ours, plus the like-for-like difference',mix(1,d1),U); ln('(c) (a) with half again as many going',mix(1.5),U)
        # error of (a): games drawn again, share and outcomes together
        x=c[f]; g=pd.DataFrame(np.column_stack([np.ones(len(x)),x.go,Z[f].values*x.go.values[:,None]])).groupby(x.game_pk.values).sum().values; i=rng.integers(0,len(g),(400,len(g))); s_=g[i].sum(1); a=s_[:,1]/s_[:,0]; go=s_[:,2:]/s_[:,1:2]; e_=(a[:,None]*(go-U)).std(0); print('     error of (a)\'s move: '+' '.join('%.2f'%x for x in e_[:6])); u=U[1]-mlb(f)[1]; mv=(mix(1)-U)[1]; print('     a runner only: ours is %+.1f over; going takes %.2f (%.2f) of it, %.0f of 100; left %.1f'%(u,-mv,e_[1],-100*mv/u,u+mv))
        full=lambda G:(U[1]-mlb(f)[1])/(U[1]-G); print('     share that would have to go to close the row: %.0f of 100 (MLB %.1f)'%(100*full(R['first alone' if OS==[1] else 'all',1][0][1]),100*c[f].go.mean()))
