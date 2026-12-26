# Where the extra spread of good hitting sits: value on contact split into homers and other hits, by launch; each season's own reading; and which ratings carry it (ours).   extra.py HE.pkl NAME=DIR,.. ..
import sys,json; from swings import *; import homeedge as H; from multiprocessing import Pool
R_='contact barrel launch rawPower vision discipline'.split()
def go(n,D,dirs=()):
    R=D[D.pa].copy(); R['u']=R.src.astype(str)+'|'+R.batter.astype(str) if dirs else R.batter.astype(str)+'|'+R.y.astype(str); R['g']=pd.factorize(R.game_pk)[0]%2; c=R.groupby('u').size(); R=R[R.u.isin(c.index[c>=300])]; bb=R.ev.str.startswith(('walk','hit_by')); con=~(R.k|bb); hr=R.ev.eq('home_run'); la=R.launch_angle; V=pd.DataFrame(dict(u=R.u,g=R.g,w=R.w,K=R.k*1.,HR=hr*1.,con=R.w.where(con),conhr=(R.w*hr).where(con),conoth=(R.w*~hr).where(con),hit=(R.w.gt(0)&~hr*1.).where(con)*1.,**{'g_%d'%i:(R.w*la.between(a,b,inclusive='left')).where(con) for i,(a,b) in enumerate(((-91,10),(10,25),(25,40),(40,91)))})); V['hit']=V.hit.astype(float)
    Q=V.groupby(['u','g']).mean().unstack().dropna(); C=lambda a,b:(np.cov(Q[a][0],Q[b][1])[0,1]+np.cov(Q[a][1],Q[b][0])[0,1])/2; s=lambda a:np.sign(C(a,a))*abs(C(a,a))**.5
    print('===== %s (%d) true sd: wOBA %.3f, on contact %.3f = homers %.3f (tie with strikeouts %.2f), other hits %.3f (tie %.2f), tie of the two %.2f | other hits a contact, points %.2f | value on contact from grounders %.3f, 10-25 %.3f, 25-40 %.3f, higher %.3f'%(n,len(Q),s('w'),s('con'),s('conhr'),C('conhr','K')/s('conhr')/s('K'),s('conoth'),C('conoth','K')/s('conoth')/s('K'),C('conhr','conoth')/s('conhr')/s('conoth'),100*s('hit'),*[s('g_%d'%i) for i in range(4)]))
    if not dirs: return
    P={d:json.load(open(d+'/players-2027.json'))['players'] for d in dirs}; X=[]; ok=[]
    for u in Q.index: d,b=u.rsplit('|',1); p=P[d].get('p'+str(int(float(b)))) or P[d].get(str(int(float(b)))); ok.append(bool(p) and 'contact' in p['ratings']); X.append([p['ratings'].get(k,np.nan) for k in R_]+[p['tendencies'].get('swingPath',50)] if ok[-1] else [np.nan]*7)
    X=np.array(X,float); m=np.isfinite(X).all(1); X=X[m]; Z=(X-X.mean(0))/X.std(0); nm=R_+['swingPath']; print('   rating sds',' '.join('%s %.1f'%v for v in zip(nm,X.std(0))),'| ties contact-power %.2f contact-barrel %.2f barrel-power %.2f contact-vision %.2f launch-power %.2f'%tuple(np.corrcoef(X.T)[i,j] for i,j in ((0,3),(0,1),(1,3),(0,4),(2,3))))
    for a,f in (('K',100),('HR',100),('con',1000),('w',1000)): y=(Q[a][0]+Q[a][1]).values[m]/2; b=np.linalg.lstsq(np.c_[Z,np.ones(len(Z))],y,rcond=None)[0][:7]; print('   %-4s a sd of each, others held:'%{'con':'wcon','w':'wOBA'}.get(a,a),' '.join('%s %+.2f'%(k,f*v) for k,v in zip(nm,b)),'| spread by ratings %.2f'%(f*(Z@b).std()))
    q=[]; 
    for d in dirs: I=[u.startswith(d+'|') for u in Q.index]; W=Q[I]; c=lambda a:max(0,np.cov(W[a][0],W[a][1])[0,1])**.5; q.append('%.2f %.2f %.3f'%(100*c('K'),100*c('HR'),c('w')))
    print('   by season, strikeouts homers wOBA:',' | '.join(q))
if __name__=='__main__':
    go('MLB',pd.read_pickle(sys.argv[1]))
    for a in sys.argv[2:]:
        n,x=a.split('=')
        with Pool(4) as P: go(n,pd.concat(P.map(H.one,[p for d in x.split(',') for p in sorted(glob.glob(d+'/pitches-*'))])),x.split(','))
