# Are 527d's two deciding results real? Changes from odd games against misses from even games, with bootstrap errors; and ours beside MLB.   python3 -I powerhalf.py HE.pkl DIR,DIR
import pandas as pd,numpy as np,sys,os,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from multiprocessing import Pool; import homeedge as H
def prep(M):
    S=M[M.swing.eq(1)&~M.description.astype(str).str.contains('bunt',na=False)].copy(); S['mi']=100.*S.whiff; S['bs']=S.bat_speed.where(S.bat_speed>50); k=[S.pitch_type,S.strikes.clip(upper=2),pd.cut(S.plate_z,[-9,1,1.6,2.2,2.9,3.5,9],labels=False),pd.cut(S.plate_x.abs(),[-1,.4,.83,1.2,9],labels=False)]
    for a,b in (('m','mi'),('b','bs'),('l','swing_length'),('a','attack_angle')): S[a]=(S[b]-S.groupby(k)[b].transform('mean')).astype(float) if b in S else np.nan
    S['g']=pd.factorize(S.game_pk)[0]%2; return S
def within(n,S):
    T=S[S.b.notna()].copy(); 
    for v in 'bmla': T[v]-=T.groupby(['batter','y'])[v].transform('mean')
    c=T[T.b.between(-8,5)]; g=T.groupby(pd.cut(T.b,[-99,-12,-8,-5,-3,-1,1,3,5,8,99])); print(n,'own swings:',' '.join('%+.1f (%.0f%%)'%(e.m.mean(),100*len(e)/len(T)) for _,e in g),'| -8 to +5 a mph %+.2f'%((c.b-c.b.mean())*c.m).sum().__truediv__(((c.b-c.b.mean())**2).sum()))
def between(n,S,k=300):
    Q=S.groupby(['batter','y','g'])[['m','b','a']].mean().unstack(); c=S.groupby(['batter','y']).size(); Q=Q[Q.index.isin(c.index[c>=k])].dropna(how='all'); C=lambda x,y:(np.cov(Q[x][0],Q[y][1])[0,1]+np.cov(Q[x][1],Q[y][0])[0,1])/2
    s=C('b','m')/C('b','b'); print(n,'between hitters (%d): a mph %+.2f'%(len(Q),s),end='')
    if Q.a.notna().all().all(): V=np.array([[C('b','b'),C('b','a')],[C('a','b'),C('a','a')]]); print('; with attack angle: a mph %+.2f, a degree %+.2f; tie of mph and angle %.2f'%(*np.linalg.solve(V,[C('b','m'),C('a','m')]),V[0,1]/(V[0,0]*V[1,1])**.5))
    else: print()
if __name__=='__main__':
    S=prep(pd.read_pickle(sys.argv[1])); within('MLB',S); between('MLB',S)
    Q=S.groupby(['batter','y','g'])[['m','b','a','l']].mean().unstack(); c=S.groupby(['batter','y']).size(); Q=Q[Q.index.isin(c.index[c>=100])].dropna(); P=Q.reset_index(); N=P.copy(); N[('y','')]=N[('y','')]-1; J=P.merge(N,on=[('batter',''),('y','')],suffixes=('','2')) if 0 else None
    q=Q.copy(); q.columns=[v+str(g) for v,g in q.columns]; q=q.reset_index(); j=q.merge(q.assign(y=q.y-1),on=['batter','y'],suffixes=('','_n')); D={v:j[v+'_n']-j[v]-(j[v+'_n']-j[v]).groupby(j.y).transform('mean') for v in ('m0','m1','b0','b1','a0','a1','l0','l1')}; D=pd.DataFrame(D)
    def est(d):
        C=lambda x,y:((d[x+'0']*d[y+'1']).mean()+(d[x+'1']*d[y+'0']).mean())/2; one=C('b','m')/C('b','b'); two=np.linalg.solve([[C('b','b'),C('b','a')],[C('a','b'),C('a','a')]],[C('b','m'),C('a','m')]); return np.array([one,*two,C('b','a')/C('b','b')])
    r=np.random.default_rng(5); B=np.array([est(D.iloc[r.integers(0,len(D),len(D))]) for _ in range(400)]); print('MLB one hitter, year to year, halves crossed (%d pairs): a mph %+.2f; with angle: a mph %+.2f, a degree %+.2f; degrees a mph %+.2f | errors %s'%(len(D),*est(D),' '.join('%.2f'%v for v in B.std(axis=0))))
    with Pool(4) as p: O=prep(pd.concat(p.map(H.one,[f for d in sys.argv[2].split(',') for f in sorted(glob.glob(d+'/pitches-*'))])))
    within('ours, W2',O); between('ours, W2',O)
