# 7b2q12 part 3: the fifteen rows, each season's own values, the bounds, where the rest go, hits with a runner on third, what a sound build shows.   python3 -I -W ignore read756.py joined4 joined4n home > out/read.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2q11')
import lib738,glob; from lib738 import *
ARMS=sys.argv[1:]; Q=.44; rng=np.random.default_rng(756)
def fix(q): # an all-safe throw home: a choice with nobody out (738 had none to count)
    i=(q.ch==4)&(q.code==1)&(q.e3!=0); q.loc[i,'n']=0; q=kind(q); q['safeH']=i; return q
D={'MLB':mlb()}; D['MLB']['safeH']=False
for a in ARMS: D[a]=fix(ours(a))
def third(L):
    i=L.v3.notna()&L.vb.notna(); c=L[i].v3.quantile([1/3,2/3]).values; return i,c
EV=((0,75),(75,85),(85,95),(95,105),(105,130)); NM=['out at home, slow','  middle','  fast']+['home first, one out, %s'%t for t in ('under 75','75 to 85','85 to 95','95 to 105','105 up')]+['home then another, none out','  one out','two elsewhere, none out','  one out','home first, level 7 on, none out','  one out']
def rows(L,named=True): # [(hits of the row, plays)], 14 shares; named: our all-safe throws home aren't called home, as MLB's sources don't
    hm=(L.to==4)&~(L.safeH if named else False); o0=L.outs==0; o1=L.outs==1; i,c=third(L); lv=(L['diff']==0)&(L.inning>6); r=[(L.hout,i&(L.v3<=c[0])),(L.hout,i&(L.v3>c[0])&(L.v3<=c[1])),(L.hout,i&(L.v3>c[1]))]
    r+=[(hm,o1&(L.ev>=a)&(L.ev<b)) for a,b in EV]+[(L.k=='H2',L.hout&o) for o in (o0,o1)]+[(L.k=='D2',o) for o in (o0,o1)]+[(hm,lv&o) for o in (o0,o1)]
    return np.array([(w[m].sum(),m.sum()) for w,m in r],float)
S={k:30/29/3 if k=='MLB' else 30/28/4 for k in D}
def val(L,named=True):
    R=rows(L,named); p=R[:,0]/np.maximum(R[:,1],1); Y=sorted(L.y.unique()); by=np.array([(lambda T:T[:,0]/np.maximum(T[:,1],1))(rows(L[L.y==y],named)) for y in Y]); n=R[:,1]; e=np.maximum((p*(1-p)/np.maximum(n,1))**.5,np.where(n/len(Y)>=100,by.std(0,ddof=1)/len(Y)**.5,0)); return 100*p,100*e,100*by,n
L={k:d[d.occ==7].reset_index(drop=True) for k,d in D.items()}; V={k:val(x) for k,x in L.items()}; M=V['MLB']
def cnt(k): x=L[k]; c=np.array([x[x.y==y].hout.sum() for y in sorted(x.y.unique())])*(30/29 if k=='MLB' else 30/28); return c.mean(),max(c.std(ddof=1)/len(c)**.5,c.mean()**.5/len(c)**.5),c
print('THE FIFTEEN ROWS: value (error) [each season], gap to MLB in errors; home first is the NAMED throws\nerrors: the larger of chance and the seasons\' own where a season has 100 plays')
Z={}
for a in ARMS:
    z=(V[a][0]-M[0])/np.hypot(V[a][1],M[1]); ca,cm=cnt(a),cnt('MLB'); z=np.append(z,(ca[0]-cm[0])/np.hypot(ca[1],cm[1])); Z[a]=z; print('\n',a,'| loaded plays',len(L[a]))
    for i,n in enumerate(NM): print('  %-34s MLB %5.1f (%.1f) [%s] | %5.1f (%.1f) [%s] | %+.1f'%(n,M[0][i],M[1][i],' '.join('%2.0f'%v for v in M[2][:,i]),V[a][0][i],V[a][1][i],' '.join('%2.0f'%v for v in V[a][2][:,i]),z[i]))
    print('  %-34s MLB %5.1f (%.1f) [%s] | %5.1f (%.1f) [%s] | %+.1f'%('outs at home on the force, a season',cm[0],cm[1],' '.join('%3.0f'%v for v in cm[2]),ca[0],ca[1],' '.join('%3.0f'%v for v in ca[2]),z[14])); print('  PAST TWO %d, PAST THREE %d'%((abs(z)>2).sum(),(abs(z)>3).sum()))
print('\nHOME FIRST with the all-safe ones in (MLB: .44 of its choices; bounds none, all)')
for n,f in [('none out',lambda x:x.outs==0),('one out',lambda x:x.outs==1)]+[('one out, %d mph up'%a,lambda x,a=a,b=b:(x.outs==1)&(x.ev>=a)&(x.ev<b)) for a,b in EV]+[('level 7 on, %d out'%o,lambda x,o=o:(x.outs==o)&(x['diff']==0)&(x.inning>6)) for o in (0,1)]:
    m=L['MLB'][f(L['MLB'])]; h,w=(m.to==4).mean()*100,(m.to==-1).mean()*100; print('  %-24s MLB %5.1f (%.1f, %.1f) | '%(n,h+Q*w,h,h+w)+' | '.join('%s %5.1f of %d'%(a,100*(x.to==4).mean(),len(x)) for a in ARMS for x in [L[a][f(L[a])]]))
print('\nWHERE THE FIRST THROW GOES, of 100: home (all safe of it), second, first, third, nowhere, choice || out at home, home and another, two elsewhere, one elsewhere, none || of throws home, out')
def w(n,x): p=lambda s:100*s.mean(); h=x[x.to==4]; print('  %-26s %5d | %5.1f (%.1f) %5.1f %5.1f %5.1f %5.1f %4.1f || %5.1f %5.1f %5.1f %5.1f %5.1f || %5.1f'%(n,len(x),p(x.to==4),p(x.safeH),p(x.to==2),p(x.to==1),p(x.to==3),p(x.to==0),p(x.to==-1),*[p(x.k==k) for k in ('H1','H2','D2','O1','N')],100*h.hout.mean()))
for o in (0,1):
    for k in L: w('%s, %d out'%(k,o),L[k][L[k].outs==o])
    for g in ('pitcher','first','second','third','short'):
        for k in ('MLB',ARMS[0],ARMS[-1]): x=L[k]; w('  %s %s'%(g,k),x[(x.outs==o)&(x.grp==g)])
print('\nONE OUT, 95 MPH UP: where it goes, and who has it');
for k in ('MLB',ARMS[0],ARMS[-1]): x=L[k]; x=x[(x.outs==1)&(x.ev>=95)]; w(k,x); print('      of 100 such balls had by '+' '.join('%s %.0f'%(g,100*(x.grp==g).mean()) for g in ('pitcher','first','second','third','short')))
# hits on low balls with a runner on third, under two out
C='game_pk at_bat_number home_team on_1b on_2b on_3b outs_when_up events launch_angle game_type game_date'.split(); b=pd.concat([pd.read_csv(f,usecols=C,low_memory=False,encoding='utf-8-sig') for f in glob.glob('/root/w/bip/bip-*.csv')]).drop_duplicates(['game_pk','at_bat_number']); bu=pd.read_pickle('/root/w/bunt639.pkl'); b=b.merge(bu,on=['game_pk','at_bat_number']); b['occ']=b.on_1b.notna()*1+b.on_2b.notna()*2+b.on_3b.notna()*4; b=b[(b.game_type=='R')&(b.home_team!='COL')&~b.bu&(b.launch_angle<=9)&(b.occ>=4)&(b.outs_when_up<2)]; b['hit']=b.events.isin(['single','double','triple'])*1; b['outs']=b.outs_when_up; b['y']=b.game_date.str[:4].astype(int)
bad=set(range(30))-set(D[ARMS[0]].park.unique().astype(int))
def l3(a): z=pd.concat([pd.DataFrame(np.fromfile('/root/w/n738/%s-%d.l3'%(a,s),'f4').reshape(-1,18).astype('f8'),columns='outs occ inn diff ev la spray d3 d4 d5 d6 hit park a3 a4 a5 a6 f'.split()).assign(y=s) for s in SEEDS],ignore_index=True); return z[~z.park.isin(bad)].reset_index(drop=True)
G={a:l3(a) for a in ARMS}; G={'MLB':b,**G}
def hv(x): p=x.hit.mean(); v=x.groupby('y').hit.mean(); return 100*p,100*max((p*(1-p)/len(x))**.5,v.std(ddof=1)/len(v)**.5)
print('\nHITS of 100 low balls (launch 9 or under), runner on third, under two out: value (error), gap to MLB in errors')
for n,f in [('all',lambda x:x.occ>0)]+[('%s, %d out'%(t,u),lambda x,o=o,u=u:(x.occ==o)&(x.outs==u)) for o,t in ((4,'third'),(5,'first and third'),(6,'second and third'),(7,'loaded')) for u in (0,1)]:
    m=hv(G['MLB'][f(G['MLB'])]); print('  %-26s MLB %5.1f (%.1f) | '%(n,*m)+' | '.join('%s %5.1f (%.1f) %+.1f'%(a,*h,(h[0]-m[0])/np.hypot(h[1],m[1])) for a in ARMS for h in [hv(G[a][f(G[a])])]))
t=pd.read_pickle('/root/w/s639.pkl'); t=t[(t.occ>=4)&(t.outs<2)&t.pos.isin((4,6))]; print('\nBY THE PLAN at short and second: hits of 100 (MLB: balls Savant charges them with; ours: the low ball nearest them by direction, so compare the steps, not the levels)')
print('  MLB   '+' | '.join('%s %5.1f (%.1f) of %d'%(c,*hv(t[t['at']==c]),(t['at']==c).sum()) for c in ('in','half','back')))
for a in ARMS:
    z=G[a]; ang=z[['a3','a4','a5','a6']].values; j=np.abs(ang-z.spray.values[:,None]).argmin(1); dd=z[['d3','d4','d5','d6']].values[np.arange(len(z)),j]; x=z[(j==1)|(j==3)].assign(d=dd[(j==1)|(j==3)]); c=np.where(x.d<118,'in',np.where(x.d<135,'half','back')); print('  %-8s'%a+' | '.join('%s %5.1f (%.1f) of %d'%(k,*hv(x[c==k]),(c==k).sum()) for k in ('in','half','back') if (c==k).sum()>30))
# what a sound build shows: two draws from MLB's own plays, one of MLB's size, one of ours
P=L['MLB']; n=len(L[ARMS[-1]]); T=[]
for _ in range(1000):
    u=rows(P.iloc[rng.integers(0,len(P),len(P))]); v=rows(P.iloc[rng.integers(0,len(P),n)]); pu,pv=u[:,0]/np.maximum(u[:,1],1),v[:,0]/np.maximum(v[:,1],1); e=(pu*(1-pu)/np.maximum(u[:,1],1)+pv*(1-pv)/np.maximum(v[:,1],1))**.5; z=(pu-pv)/np.where(e>0,e,1); z=np.append(z,rng.normal()); T.append(((abs(z)>2).sum(),(abs(z)>3).sum()))
T=np.array(T); print('\nA SOUND BUILD (two draws of MLB\'s own plays, 1,000 times): rows past two: none %.0f, one %.0f, two %.0f, three or more %.0f of 100; any past three %.1f of 100'%(*[100*(T[:,0]==k).mean() for k in (0,1,2)],100*(T[:,0]>2).mean(),100*(T[:,1]>0).mean()))
y=sorted(P.y.unique()); print('MLB year against year, rows past two errors of 14: '+', '.join('%d-%d %d'%(a,b,(abs((p-q)/np.hypot(e,f))>2).sum()) for a,b in ((y[0],y[1]),(y[0],y[2]),(y[1],y[2])) for (p,e),(q,f) in [[(lambda T:(T[:,0]/np.maximum(T[:,1],1),np.maximum((lambda r:(r*(1-r)/np.maximum(T[:,1],1))**.5)(T[:,0]/np.maximum(T[:,1],1)),.01)))(rows(P[P.y==t])) for t in (a,b)]]))
