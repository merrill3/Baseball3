# 7b2g10 parts 1 and 2: checks on the lead (the hands' own markers, other fits, other planes), its splits, and who these hitters are.   python -I -W ignore part1.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lead10 import *; from bat10 import files; import ezc3d
Q=[.1,.25,.5,.75,.9]; T=lambda v,f='%.1f':' '.join(f%x for x in np.asarray(v,float).ravel()); F={r.ss:r.f for r in files().itertuples()}; SS={}
def body(a):   # hands and trunk at contact, pull side +; other fits of the lead
    ss,side,k,tc=a; c=ezc3d.c3d(F[ss]); X=c['data']['points'][:3]*39.3701; L=c['parameters']['POINT']['LABELS']['value']; sg=1 if side=='R' else -1; g=lambda ns:np.nanmean([X[:,L.index(n)].T for n in ns if n in L],0)*[1,sg,1]
    pel,th=g(['LASI','RASI','LPSI','RPSI']),g(['C7','CLAV','T10','STRN']); x=SS[ss]; P,A,t=x; o=dict(ss=ss,com=(.55*pel+.45*th)[k]); hd=lambda n:smooth(g(n),t,k,tc,45,5)[1][0]*MPH; a0=unit(smooth(A,t,k,tc,45,5)[0])[0]
    top,bot=(['RFIN'],['LFIN']) if side=='R' else (['LFIN'],['RFIN']); o['top'],o['bot']=[hd(n)@a0 for n in (top,bot)]; o['hand']=np.linalg.norm(hd(top+bot)); L_=33.4-TIP; o['knob']=smooth(P-A*L_,t,k,tc,45,5)[1][0]@a0*MPH
    for n,ms,dg in (('30/4',30,4),('35/5',35,5),('60/6',60,6)): o[n]=np.degrees(np.arcsin(np.clip(unit(smooth(P,t,k,tc,ms,dg)[1])[0]@unit(smooth(A,t,k,tc,ms,dg)[0])[0],-1,1)))
    v=unit(P[k]-P[k-1]); o['step']=np.degrees(np.arcsin(v@unit(A[k]+A[k-1]))); i=np.arange(len(t))
    for w in (15,25,40,55):
        s=(t>=tc-w)&(i<=k); U=np.linalg.svd(P[s]-P[s].mean(0))[2][2]; U*=np.sign(U[2]); o['tilt%d'%w]=np.degrees(np.arccos(U[2])); o['off%d'%w]=np.degrees(np.arcsin(a0@U))
    return o
def load():
    d=pd.read_pickle('/root/obp/lead.pkl'); d=d[(d.rough<1.2)&d.late.between(-2,3)].reset_index(drop=True); m=pd.read_csv(R+'metadata.csv').set_index('session_swing'); h=pd.read_csv(R+'poi/hittrax.csv').set_index('session_swing'); d=d.join(m[['user','highest_playing_level','hitter_side','exit_velo_mph_x']],on='ss').join(h,on='ss'); return d.rename(columns=dict(highest_playing_level='level',hitter_side='side',exit_velo_mph_x='ev'))
def spread(d,c): u=d.groupby('user')[c]; n=u.size(); w=np.sqrt((u.var()*(n-1)).sum()/(n-1).sum()); b=np.sqrt(max(0,u.mean().var()-(w**2/n).mean())); return b,w
def slope(d,y,xs,B=400):   # y on the xs together, by hitter resampled
    X=np.column_stack([np.ones(len(d))]+[d[x] for x in xs]); Y=d[y].values; us=d.user.values; ix=[np.flatnonzero(us==u) for u in np.unique(us)]; b=np.linalg.lstsq(X,Y,rcond=None)[0]; r=np.random.default_rng(1); s=[]
    for _ in range(B): i=np.concatenate([ix[j] for j in r.integers(0,len(ix),len(ix))]); s.append(np.linalg.lstsq(X[i],Y[i],rcond=None)[0])
    M=d[xs+[y]]-d.groupby('user')[xs+[y]].transform('mean'); w=np.linalg.lstsq(M[xs],M[y],rcond=None)[0]; return b[1:],np.std(s,0)[1:],w
if __name__=='__main__':
    d=load(); print('swings read %d of 607 with a bat, hitters %d (rough or no clean contact: %d)'%(len(d),d.user.nunique(),607-len(d)))
    for x in pickle.load(open('/root/obp/pose.pkl','rb')):
        u=list(x['use'])
        if not {0,1,2}<=set(u): continue
        T_=x['T']; a=T_[u.index(0)]; b=(T_[u.index(1)]+T_[u.index(2)])/2; Ln=np.linalg.norm(b-a); ax=(b-a)/Ln; sg=[1,1 if x['side']=='R' else -1,1]
        for ss,(Qr,t,_,_) in zip(x['ss'],x['P']):
            if ss in set(d.ss): A=np.einsum('nij,j->ni',Qr,ax)*sg; P=(np.einsum('nij,j->ni',Qr,a+ax*(Ln-TIP))+t)*sg; SS[ss]=(P,A,None)
    j=pd.read_csv('/root/obp/raw/joint_angles.csv',usecols=['session_swing','contact_time']).groupby('session_swing').contact_time.first()
    for ss in SS: P,A,_=SS[ss]; SS[ss]=(P,A,clock(P,int(round(j[ss]*360)))[0])
    with Pool(4) as P_: b=pd.DataFrame(P_.map(body,[(r.ss,r.side,r.k,r.tc) for r in d.itertuples()],chunksize=8))
    d=d.merge(b,on='ss'); d['front']=d.px-np.array(d.com.tolist())[:,0]; d['ins']=(d.py+np.where(d.side=='R',1,-1)*np.median(np.where(d.side=='R',-d.py,d.py)))/12; d['z']=d.pz/12; d['away']=abs(d.py-np.array(d.com.tolist())[:,1]); d['sp10']=d.speed/10; d['f10']=d.front/10; d['off_tilt']=d.tilt-d.hang; d['flat']=d.hangsq-d.hang
    print('\n### 1. At contact: mean, sd; 10 25 50 75 90; between hitters, within one')
    for n,c in (('lead, degrees (tip ahead +)','lead'),('speed along the bat, mph (toward the tip +)','along'),('the same lead in the 40-thousandths plane','inplane'),('turn round the vertical from hit3\'s square bat','turn'),('barrel above its plane','offplane'),('bat below level (hang)','hang'),('the 40-thousandths plane\'s tilt','tilt'),('hang of hit3\'s square bat','hangsq'),('that less the bat\'s own hang (flatter +)','flat'),('climb','climb'),('pointing (pull +)','ad'),('bat speed 6 in from the tip','speed'),('hands\' speed','hand')): print('  %-50s %6.2f %5.2f | %s | %.1f %.1f'%(n,d[c].mean(),d[c].std(),T(d[c].quantile(Q)),*spread(d,c)))
    print('  hitters whose average lead is under 0: %d of %d; swings under 0: %.1f of 100; over +3: %.1f; error of the mean, hitters drawn again: %.2f'%((d.groupby('user').lead.mean()<0).sum(),d.user.nunique(),100*(d.lead<0).mean(),100*(d.lead>3).mean(),d.groupby('user').lead.mean().std()/np.sqrt(d.user.nunique())))
    print('### checks: lead by other fits (30/4, 35/5, 60/6, the plain last step, which sits 1.5 thousandths early):',T([d[c].mean() for c in ('30/4','35/5','60/6','step')],'%.2f'),'| speed along the bat: knob %.1f, lower hand\'s finger marker %.1f, upper hand\'s %.1f | righties %.2f lefties %.2f'%(d.knob.mean(),d.bot.mean(),d.top.mean(),d[d.side=='R'].lead.mean(),d[d.side=='L'].lead.mean()))
    print('### the plane by window, 15 25 40 55 thousandths: tilt',T([d['tilt%d'%w].mean() for w in (15,25,40,55)]),'| barrel above it',T([d['off%d'%w].mean() for w in (15,25,40,55)]))
    print('### into contact, thousandths before 0 1 2 3 5 8 10 15 (means)')
    ix=[0,1,2,3,5,8,10,15]
    for n,c in (('lead','Llead'),('climb','Lcl'),('pointing','Lad'),('bat\'s own bearing','Lhaa'),('hang','Lhang'),('speed','Lsp')): X=np.array(d[c].tolist()); print('  %-20s %s | a thousandth over the last 5: %.2f (sd %.2f)'%(n,T(X[:,ix].mean(0)),((X[:,0]-X[:,5])/5).mean(),((X[:,0]-X[:,5])/5).std()))
    print('### slopes together: 10 in more in front of the trunk, a foot inside, a foot higher, 10 mph of bat (hitters drawn again), and inside one hitter')
    for c in ('lead','along','turn','offplane','flat','hang','tilt','climb','ad'): s,e,w=slope(d,c,['f10','ins','z','sp10']); print('  %-9s %s (%s) | within %s'%(c,T(s,'%+.1f'),T(e),T(w,'%+.1f')))
    s1=[slope(d,'lead',[c]) for c in ('f10','ins','z','sp10','climb','ad','tilt')]; print('  lead on each alone (front, inside, height, bat 10 mph, climb, pointing, tilt):',' '.join('%+.2f (%.2f)'%(s[0][0],s[1][0]) for s in s1))
    for n,c in (('front of trunk','front'),('inside, ft','ins'),('height','z'),('bat speed','speed'),('pointing','ad')): k=pd.qcut(d[c],5,labels=False); print('  lead by fifths of %-15s at %s: %s | turn %s | flatter %s'%(n,T(d.groupby(k)[c].mean()),T(d.groupby(k).lead.mean()),T(d.groupby(k).turn.mean()),T(d.groupby(k).flat.mean())))
    print('### 2. by level: swings, hitters, bat speed, exit speed, lead, along, flatter, climb, tilt, pointing')
    for l,g in d.groupby('level'): print('  %-12s %4d %3d | %s'%(l,len(g),g.user.nunique(),T([g[c].mean() for c in ('speed','ev','lead','along','flat','climb','tilt','ad')])))
    print('  pitch, HitTrax: mph 10 50 90 %s, its angle %s; launch %s'%(T(d.pitch[d.pitch>30].quantile([.1,.5,.9])),T(d.pitch_angle[d.pitch_angle<0].quantile([.1,.5,.9])),T(d.la.quantile([.1,.5,.9])))); print('  faster than 72 mph: swings %d, lead %.2f, flatter %.2f, turn %.2f'%((d.speed>72).sum(),*d[d.speed>72][['lead','flat','turn']].mean()))
    d.to_pickle('/root/obp/d1.pkl')
