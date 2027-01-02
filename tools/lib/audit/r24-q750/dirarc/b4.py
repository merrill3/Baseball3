import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from my import *
m,info=mlb(); o=ours(); o=o[~o.high].reset_index(drop=True); m['cl']=m.who; o['cl']=o.y; o['fair']=o.route==6; o['st']=np.nan
ED=np.arange(12,49,3); FL=float(sys.argv[1]) if len(sys.argv)>1 else 50
def prep(q):
    q=q[q[['bs','dep','ins','mph','z']].notna().all(axis=1)&(q.bs>=FL)].reset_index(drop=True); q['side']=np.digitize(q.ins,[-.304,.168]); q['v']=np.digitize(q.mph,[86,93]); q['k']=np.digitize(q.dep,ED)-1; u=pd.factorize(q.unit)[0]; n=np.bincount(u); q['own']=q.bs-(np.bincount(u,q.bs)/n)[u]; q['slow']=q.kind>0; return q
M,O=prep(m),prep(o)
def line(q,c='own',f='%+.2f'): return T([q[c][q.k==j].mean() if (q.k==j).sum()>=30 else np.nan for j in range(12)],f)
print('floor %g. Bat speed less the batter\'s own mean (own mean over all that batter-side\'s touched balls), by 3-inch step from 12'%FL)
for nm,fm,fo in (('all',lambda q:q.bs>0,None),('fastballs',lambda q:~q.slow,None),('slow pitches',lambda q:q.slow,None),('fair',lambda q:q.fair,None),('foul',lambda q:~q.fair,None),('fast fair',lambda q:~q.slow&q.fair,None),('fast foul',lambda q:~q.slow&~q.fair,None),('slow fair',lambda q:q.slow&q.fair,None),('slow foul',lambda q:q.slow&~q.fair,None),
                 ('fast 93 up',lambda q:~q.slow&(q.mph>=93),None),('fast under 93',lambda q:~q.slow&(q.mph<93),None),('slow 86 up',lambda q:q.slow&(q.mph>=86),None),('slow under 80',lambda q:q.slow&(q.mph<80),None)):
    print(' %-13s MLB '%nm,line(M[fm(M)])); print(' %-13s ours'%'',line(O[fm(O)]))
print('\n slow-pitch share by step: MLB',line(M.assign(s=100.*M.slow),'s','%.0f'),'| ours',line(O.assign(s=100.*O.slow),'s','%.0f'))
print(' foul share by step:       MLB',line(M.assign(s=100.*~M.fair),'s','%.0f'),'| ours',line(O.assign(s=100.*~O.fair),'s','%.0f'))
print(' mean pitch mph by step:   MLB',line(M,'mph','%.1f'),'| ours',line(O,'mph','%.1f'))
print(' two-strike share by step: MLB',line(M.assign(s=100.*(M.st>=2)),'s','%.0f'))
print(' MLB own-less by strikes: under two',line(M[M.st<2]),'| two',line(M[M.st>=2]))
print(' MLB fair with exit speed tracked only',line(M[M.fair&M.ev.notna()]),'| fouls tracked',line(M[~M.fair&M.ev.notna()]),'| fouls untracked',line(M[~M.fair&M.ev.isna()]))
# the far step against the 33-36 step, with errors
def drop(q,mlb_):
    a=q[q.k==7]; b=q[q.k==11]
    if mlb_:
        x=pd.concat([a.assign(w=-1.),b.assign(w=1.)]); c=pd.factorize(x.cl)[0]; d=b.own.mean()-a.own.mean(); r=np.bincount(c,np.where(x.w>0,(x.own-b.own.mean())/len(b),-(x.own-a.own.mean())/len(a))); return d,np.sqrt((r**2).sum())
    Y=[q[(q.k==11)&(q.y==s)].own.mean()-q[(q.k==7)&(q.y==s)].own.mean() for s in (631,632,633,634)]; return b.own.mean()-a.own.mean(),np.std(Y,ddof=1)/2
print('\n own-less bat speed, step 45-48 less step 33-36 (error): MLB | ours')
for nm,fm in (('all',lambda q:q.bs>0),('fastballs',lambda q:~q.slow),('slow',lambda q:q.slow),('fair',lambda q:q.fair),('foul',lambda q:~q.fair),('fast fair',lambda q:~q.slow&q.fair),('fast foul',lambda q:~q.slow&~q.fair),('slow fair',lambda q:q.slow&q.fair),('slow foul',lambda q:q.slow&~q.fair),('outside',lambda q:q.side==0),('middle',lambda q:q.side==1),('inside',lambda q:q.side==2)):
    print('  %-10s %+.2f (%.2f) | %+.2f (%.2f)'%(nm,*drop(M[fm(M)],True),*drop(O[fm(O)],False)))
