# Who is off in the 1st inning? Every hitter and pitcher against his own level (the tests of gemini/home-edge.md's answer; state.md 525a).   python3 -I homewho.py HE.pkl
import pandas as pd,numpy as np,sys
D=pd.read_pickle(sys.argv[1]).sort_values(['game_pk','at_bat_number','pitch_number']).reset_index(drop=True); P=D[D.pa].copy(); P['bb']=P.ev.eq('walk')
P['bf']=P.groupby(['game_pk','pitcher']).cumcount()+1; P['bpa']=P.groupby(['game_pk','batter']).cumcount()+1; P['po']=P.groupby(['game_pk','h']).cumcount()+1; P['sp']=P.groupby(['game_pk','h']).pitcher.transform('first').eq(P.pitcher); P['same']=P.stand==P.p_throws
P['sub']=(P.bpa==1)&(P.po>9)
def exp(c,kb,kp):
    lg=P[c].mean(); g=lambda k,m:(P.groupby(['y',k])[c].transform('sum')+lg*m)/(P.groupby(['y',k])[c].transform('size')+m); b,p=g('batter',kb),g('pitcher',kp)
    if c=='w': e=b+p-lg
    else: o=(b/(1-b))*(p/(1-p))/(lg/(1-lg)); e=o/(1+o)
    r=P[c]-e; return r-r.groupby([P.stand,P.p_throws]).transform('mean')
P['rk'],P['rw'],P['rb']=exp('k',60,70),exp('w',250,300),exp('bb',120,150)
f=lambda q:'k %+.1f w %+.0f bb %+.1f'%(100*q.rk.mean(),1000*q.rw.mean(),100*q.rb.mean()); se=lambda q:'(se k %.1f w %.0f)'%(100*q.rk.std()/len(q)**.5,1000*q.rw.std()/len(q)**.5)
def two(l,q): v,h=q[q.h==0],q[q.h==1]; print('  %-26s visiting hitters %s | home hitters %s | gap k %+.1f w %+.0f %s'%(l,f(v),f(h),100*(h.rk.mean()-v.rk.mean()),1000*(h.rw.mean()-v.rw.mean()),se(v)))
s=P[P.sp]; print('1 against their own season level (batter, pitcher, hands), starters by batters faced; k and bb per 100, w in points')
for l,a,b in (('1-3',1,3),('4-5',4,5),('6-9',6,9),('10-12',10,12),('13-18',13,18),('19-27',19,27)): two(l,s[s.bf.between(a,b)])
print('1b by inning (TTO 1 only)'); [two('inning %d, first time'%i,s[(s.bf<=9)&(s.inning==i)]) for i in (1,2,3)]
print('2 1st inning by game of the series and doubleheaders')
G=P[P.h==0].groupby(['home_team','game_date','game_pk']).batter.agg(set).reset_index().sort_values(['home_team','game_date','game_pk']); sg=[];pr=None
for ht,dt,gp,b in G.itertuples(index=False): k=1 if pr is None or pr[0]!=ht or len(b&pr[1])<4 else k+1; sg.append(k); pr=(ht,b)
G['sg']=sg; D['bz']=D.batter_days_since_prev_game if 'batter_days_since_prev_game' in D else np.nan; G['dh']=G.groupby(['home_team','game_date']).game_pk.transform('size'); P=P.merge(G[['game_pk','sg','dh']],on='game_pk'); one=P[(P.inning==1)&P.sp]
[two('series game %s'%l,one[one.sg.between(a,b)&(one.dh==1)]) for l,a,b in (('1',1,1),('2',2,2),('3+',3,9))]; e=P[P.dh==2]; a=G[G.dh==2].groupby(['home_team','game_date']).game_pk.rank(); G.loc[a.index,'dn']=a; e=e.merge(G[['game_pk','dn']],on='game_pk'); [two('doubleheader game %d'%j,e[(e.inning==1)&(e.dn==j)]) for j in (1,2)]
print('3 a hitter s first time up, by when it comes'); [two(l,q) for l,q in (('starter, innings 1',P[(P.bpa==1)&(P.inning==1)]),('starter, innings 2-3',P[(P.bpa==1)&P.inning.between(2,3)&~P['sub']]),('substitute, first time up',P[P['sub']&(P.inning<=8)]),('substitute, later times',P[(P.bpa>1)&P.groupby(['game_pk','batter'])['sub'].transform('max')]),('second time up vs starter',P[(P.bpa==2)&P.sp]),('second time up vs reliever',P[(P.bpa==2)&~P.sp]))]
own=P.groupby(['y','pitcher']).agg(sr=('sp','mean')); P=P.join(own,on=['y','pitcher']); one=P[(P.inning==1)&P.sp]; print('4 1st inning, starter is an opener (starts under 30 % of his batters) or a regular'); two('opener',one[one.sr<.3]); two('regular',one[one.sr>.9])
o=P[(P.bf<=9)&~P.sp]; print('5 long relievers and all relievers, batters 1-3, 4-9'); two('1-3',o[o.bf<=3]); two('4-9',o[o.bf>3])
print('6 bat speed against the hitter s own (mph), exit speed likewise: inning 1, 2-3, 4-6, 7-8'); b=D[D.bat_speed>50].copy(); b['r']=b.bat_speed-b.groupby(['y','batter']).bat_speed.transform('mean'); b['st']=b.groupby(['strikes','pitch_type']).r.transform('mean'); b['r']-=b.st; print('  visitors',' '.join('%+.2f'%b[(b.h==0)&b.inning.between(i,j)].r.mean() for i,j in ((1,1),(2,3),(4,6),(7,8))),'home',' '.join('%+.2f'%b[(b.h==1)&b.inning.between(i,j)].r.mean() for i,j in ((1,1),(2,3),(4,6),(7,8))))
w=D[D.swing.eq(1)].copy(); w=w.merge(P[['game_pk','at_bat_number','bpa','sp','bf']],on=['game_pk','at_bat_number'],how='inner'); lg=w.whiff.mean(); g=lambda k,m:(w.groupby(['y']+k).whiff.transform('sum')+lg*m)/(w.groupby(['y']+k).whiff.transform('size')+m); w['r']=w.whiff-g(['batter'],100)-g(['pitcher','pitch_type'],60)+lg; w['z']=(w.e//3).clip(-4,4); w['r']-=w.groupby(['z','strikes']).r.transform('mean'); print('7 misses per 100 swings against own level (hitter, pitcher and type, place, strikes): visitors | home'); 
for l,q in (('bf 1-3',w[w.sp&w.bf.le(3)]),('4-5',w[w.sp&w.bf.between(4,5)]),('6-9',w[w.sp&w.bf.between(6,9)]),('10-18',w[w.sp&w.bf.between(10,18)]),('19-27',w[w.sp&w.bf.between(19,27)]),('relief 1-3',w[~w.sp&w.bf.le(3)])): print('  %s %+.1f | %+.1f (se %.1f)'%(l,100*q[q.h==0].r.mean(),100*q[q.h==1].r.mean(),100*q[q.h==0].r.std()/(q.h==0).sum()**.5))
