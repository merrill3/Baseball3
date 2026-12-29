# 7b2z part 1: every chance, a row each: the play kind, the runner (Savant's number), tried or not, put out or not, and the situation. Writes /root/w/ch.pkl.   python3 -I -W ignore chances.py > out/chances.txt
#   After who.py and /root/w/bip (Savant's balls in play, from ../r24-07b2o/fetch.sh's files). Counts only are printed.
import pandas as pd,numpy as np,glob,os,re,importlib.util as iu
from concurrent.futures import ProcessPoolExecutor as Pool
H=os.path.dirname(os.path.abspath(__file__)); s=iu.spec_from_file_location('m',H+'/../r24-07b2w/mlb638.py'); m=iu.module_from_spec(s); s.loader.exec_module(m)
C='game_pk game_date home_team away_team at_bat_number inning inning_topbot on_1b on_2b on_3b outs_when_up events game_type batter stand p_throws hc_x hc_y hit_distance_sc launch_speed launch_angle hit_location fielder_7 fielder_8 fielder_9'.split()
def rd(f): return pd.read_csv(f,usecols=C,low_memory=False,encoding='utf-8-sig')
CON=set('FXYR')   # met by the bat, the ball dead or in play: foul, in play, the same on a pitchout (a steal can't be scored on these; a foul tip is live, so it is left out)
def marks(old,new):
    """the pitches of one play row that are new: (balls, strikes, mark, met) each; old: the string up to the last row of this plate appearance"""
    b=k=0; o=[]; go=False; i=0; n=len(old) if new.startswith(old) else 0
    for j,c in enumerate(new):
        if c=='>': go=True; continue
        if c in '*+.123N': continue
        if j>=n and c in CON: o.append((b,k,go))
        if c in 'BIPV': b+=1
        elif c in 'CSKMQAT' : k+=1
        elif c in 'FLOR': k=min(k+1,2)
        go=False
    return o
if __name__=='__main__':
    with Pool(4) as p: b=pd.concat(p.map(rd,sorted(glob.glob('/root/w/bip/bip-*.csv'))))
    b=b.drop_duplicates(['game_pk','at_bat_number']); b=b[(b.game_type=='R')&(b.events!='catcher_interf')].sort_values(['game_pk','at_bat_number'])
    b['h']=(b.inning_topbot=='Bot')*1; b['occ']=b.on_1b.notna()*1+b.on_2b.notna()*2+b.on_3b.notna()*4; b['k']=b.groupby(['game_pk','inning','h']).cumcount()
    W=pd.read_pickle('/root/w/who.pkl'); e=W.ev.str.replace(r'[!?#]','',regex=True); W['e']=e; W['row']=np.arange(len(W)); W['home']=W.home.map(lambda t:m.TEAM.get(t,t)); W['vis']=W.vis.map(lambda t:m.TEAM.get(t,t)); W['club']=np.where(W.h==1,W.home,W.vis)
    ros=pd.concat([pd.read_csv(f,header=None,names='id l f b t tm pos'.split()) for f in glob.glob('/home/user/chadwickbureau/retrosheet/seasons/202[456]/*.ROS')]).drop_duplicates('id').set_index('id'); W['ph']=(W.p.map(ros.t)=='L')*1
    # the k-th ball in play of a half is the k-th in both (r24-07b2q4/bunts.py), kept where bases and outs agree
    R=W[e.str.match(r'(?:\d|FC|E\d|S(?!B)|D(?!I)|T|H(?!P))')&~e.str.match(r'FLE|\d*E\d/TH$')].copy(); R['date']=R.gid.str[3:7]+'-'+R.gid.str[7:9]+'-'+R.gid.str[9:11]; R['k']=R.groupby(['gid','inn','h']).cumcount()
    S={g:x.set_index(['inning','h','k'])[['occ','outs_when_up']] for g,x in b.groupby('game_pk')}; D=b.drop_duplicates('game_pk').groupby(['game_date','home_team']).game_pk.apply(list).to_dict(); out=[]; lost=0
    for g,x in R.groupby('gid'):
        y=x.rename(columns={'inn':'inning'}).set_index(['inning','h','k'])[['occ','outs','row']]; best=None
        for q in D.get((x.date.iloc[0],x.home.iloc[0]),[]):
            j=S[q].join(y,how='inner',rsuffix='_r'); a=(j.occ==j.occ_r)&(j.outs_when_up==j.outs)
            if best is None or a.mean()>best[0]: best=(a.mean(),q,j[a])
        if best is None or best[0]<.5: lost+=1; continue
        j=best[2].reset_index(); j['game_pk']=best[1]; out.append(j[['game_pk','inning','h','k','row']])
    z=b.merge(pd.concat(out),on=['game_pk','inning','h','k']); print('balls in play',len(b),'joined',len(z),'games lost',lost)
    j=z.merge(W.drop(columns=['occ','h','home']),on='row',suffixes=('','_w')); 
    a=pd.concat([j[['bat','batter']].set_axis(['r','s'],axis=1)]+[j[j['on_%db'%k].notna()][['w%d'%k,'on_%db'%k]].set_axis(['r','s'],axis=1) for k in (1,2,3)]); M=a.groupby('r').s.agg(lambda x:x.value_counts().index[0]).astype(int); print('runner on the base the same man in both, of 100:',[round(100*(j[j['on_%db'%k].notna()]['w%d'%k].map(M)==j[j['on_%db'%k].notna()]['on_%db'%k]).mean(),2) for k in (1,2,3)],'men',len(M))
    j['home']=j.home_team; j0=j.drop_duplicates('gid').set_index('gid').game_pk
    ex=j.e; bunt=ex.str.contains(r'/B[GPLF]?(?:\d|/|\.|$|-|S|\+)')|ex.str.contains('/SH'); err=ex.str.contains(r'E\d'); head=ex.str.split(r'[/.]',regex=True).str[0]
    print('bunts left out',int(bunt.sum()),'plays with an error left out (singles, doubles, outfield catches)',int((err&ex.str.match(r'S|D|[789]')).sum()))
    j=j[~bunt&~err].copy(); ex=j.e; head=ex.str.split(r'[/.]',regex=True).str[0]; j['fl']=ex.str.extract(r'^(?:S|DGR|D|T)?(\d)')[0]; j['fl']=pd.to_numeric(j.fl).fillna(j.hit_location).fillna(0)
    X=['dir','ft','hit_distance_sc','launch_speed','launch_angle','fl','stand','outs','occ','lead','inn','full']
    j['dir']=np.degrees(np.arctan2(j.hc_x-125.42,198.27-j.hc_y)); j['ft']=2.4957*np.hypot(j.hc_x-125.42,198.27-j.hc_y); j['stand']=(j.stand=='L')*1; j['full']=(j.cnt=='32')*1; j['ge']=j.pit.str.contains(r'>[*]?[XY]$')*1
    def kind(n,m0,base,to):
        """tries: past the base he is given, or put out going for a base from 'to' on; held: on the base before 'to'; anything else is left out and counted"""
        q=j[m0&j['w%d'%base].ne('')].copy(); en=q['e%d'%base]; x=q.e.str.extract(r'%dX([23H])'%base)[0].replace('H','4'); x=pd.to_numeric(x); rel=x
        up=en>=to; ot=(en==0)&(rel>=to); held=(en>0)&(en<to); 
        if n in ('tag3','tag2'):
            # a catch and a throw: 9(B)2(3) names the base in who has the ball last
            f=q.e.str.extract(r'(\d)\(%d\)'%base)[0]; ot=(en==0)&((rel>=to)|(rel.isna()&(f==('2' if base==3 else '5'))))
        k=up|ot|held; r=q[k]; r=pd.DataFrame(dict(kind=n,w=r['w%d'%base],go=(up|ot)[k]*1,out=ot[k]*1,y=r.y,club=r.club,opp=np.where(r.h==1,r.vis,r.home),gid=r.gid,row=r.row,ge=r.ge,**{c:r[c] for c in X},of=r.fl.map(lambda v:v)))
        print('  %-7s chances %6d (years %s) tried %5.1f of 100, put out %4.1f of 100 tries; left out (put out another way) %d'%(n,len(r),' '.join(str((r.y==y).sum()) for y in (2024,2025,2026)),100*r.go.mean(),100*r.out.sum()/r.go.sum(),int((~k).sum()))); return r
    single=ex.str.match(r'S\d*(?:/|\.|$)'); dbl=ex.str.match(r'D\d*(?:/|\.|$)')&~ex.str.match('DGR'); fly=ex.str.match(r'[789](?:\(B\))?\d*(?:\(\d\))?(?:/|\.|$)')&(j.bend==0)&(j.outs<2)&~ex.str.match(r'[789][1-6]+(?:/|\.|$)')
    print('\nCHANCES'); O=[kind('1to3',single&((j.occ&3)==1),1,3),kind('2toH',single&((j.occ&2)==2),2,4),kind('1toH',dbl&((j.occ&1)==1),1,4),kind('tag3',fly&((j.occ&4)==4),3,4),kind('tag2',fly&((j.occ&6)==2),2,3)]
    # steals of second, a plate appearance at a time; and the going mark on pitches the bat met
    W['pa']=((W.gid!=W.gid.shift())|(W.inn!=W.inn.shift())|(W.h!=W.h.shift())|(W.bat!=W.bat.shift())|(W.bend.shift()!=-1)).cumsum(); st=W[(W.occ&3)==1].copy()
    st['go']=st.e.str.contains(r'(?:^|[+;])(?:SB2|CS2|POCS2)')*1; st['out']=((st.go==1)&(st.e1==0))*1; g=st.groupby(['pa','w1'],sort=False); q=g.first().reset_index(); q['go']=g.go.max().values; q['out']=g.out.max().values
    base=dict(club='club',gid='gid',row='row',outs='outs',occ='occ',lead='lead',inn='inn',ph='ph',y='y')
    q=pd.DataFrame(dict(kind='steal',w=q.w1,go=q.go,out=q.out,opp=np.where(q.h==1,q.vis,q.home),**{k:q[v] for k,v in base.items()})); print('  steal   chances %6d (years %s) tried %5.1f of 100, put out %4.1f of 100 tries'%(len(q),' '.join(str((q.y==y).sum()) for y in (2024,2025,2026)),100*q.go.mean(),100*q.out.sum()/q.go.sum())); O.append(q)
    W['old']=W.groupby('pa').pit.shift().fillna(''); st=W[((W.occ&3)==1)&(W.outs<2)&W.pit.ne('')]; r=[]
    for t in st.itertuples(index=False):
        for bb,k,g0 in marks(t.old,t.pit): r.append((t.w1,int(g0),t.club,t.gid,t.row,t.outs,t.occ,t.lead,t.inn,t.ph,t.y,bb,k,t.vis if t.h==1 else t.home))
    q=pd.DataFrame(r,columns='w go club gid row outs occ lead inn ph y balls strikes opp'.split()); f=(q.balls==3)&(q.strikes==2); print('  mark    met pitches, full count: %d, marked %.1f of 100 (left out)'%(f.sum(),100*q[f].go.mean())); q=q[~f].assign(kind='mark',out=0); print('  mark    chances %6d (years %s) marked %.2f of 100'%(len(q),' '.join(str((q.y==y).sum()) for y in (2024,2025,2026)),100*q.go.mean())); O.append(q)
    d=pd.concat(O,ignore_index=True); d['who']=d.w.map(M); print('no Savant number',int(d.who.isna().sum())); d=d[d.who.notna()]; d['who']=d.who.astype(int); d['gid']=d.gid.map(j0).astype(str); print('no game number',int((d.gid=='nan').sum())); d.to_pickle('/root/w/ch.pkl'); M.to_pickle('/root/w/ids.pkl')
    print('\nIN A RUNNER-SEASON: runner-seasons with any, chances at the 10th 50th 90th, with 10 or more, with 20 or more'); g=d.groupby(['kind','who','y']).size()
    for n in ('1to3','2toH','1toH','tag3','tag2','steal','mark'): v=g[n]; print('  %-6s %4d | %s | %d %d'%(n,len(v),' '.join('%.0f'%x for x in np.percentile(v,[10,50,90])),(v>=10).sum(),(v>=20).sum()))
