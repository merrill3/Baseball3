# 4b10h part 1: where a faster bat loses exit speed: the share of the most possible exit speed ("squared up" at 80 %) for the slowest, middle and fastest thirds of hitters' usual bat speed, whole curves; and what a mph changes at each point of the curve, by kind, direction, launch and in one hitter from year to year.   part1.py HE.pkl NAME=DIR,DIR ..
import sys,os,json,glob; H_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H_+'/../r24arch',H_+'/../r24-04b10d']; import numpy as np,pandas as pd,homeedge as H,ours; from multiprocessing import Pool
H.C+=['timing']; T='FF SI FC SL ST CU CH FS'.split(); C=np.array([.3,.4,.5,.6,.7,.75,.8,.85,.9,.95,1.0]); F=lambda a,f='%.1f':' '.join(f%v if np.isfinite(v) else '.' for v in a)
def tab(D,o=()):
    D=D.copy(); D['u']=(D.src.astype(str) if o else D.y.astype(str))+'|'+D.batter.astype(str); n=D[D.pa].groupby('u').size(); D=D[D.u.isin(n.index[n>=300])&D.swing.eq(1)&(D.bat_speed>50)]; g=D.groupby('u'); b=g.bat_speed.mean().astype(float)
    if o: P={d:json.load(open(d+'/players-2027.json'))['players'] for d in o}; a=pd.Series([(P[u.rsplit('|',1)[0]].get('p'+u.rsplit('|',1)[1]) or {}).get('tendencies',{}).get('swingPath',np.nan) for u in b.index],b.index)
    else: a=g.attack_angle.mean().astype(float)
    X=D[D.pa&~(D.k|D.ev.astype(str).str.startswith(('walk','hit_by')))&D.launch_speed.notna()&D.launch_angle.notna()&D.release_speed.notna()].copy(); X['t']=X.pitch_type.replace({'KC':'CU','CS':'CU','SV':'ST'}).map({k:i for i,k in enumerate(T)}); X=X[X.t.notna()]; X['t']=X.t.astype(int); X['g']=np.array([0,0,0,1,1,1,2,2])[X.t]
    X['in_']=-X.plate_x*np.where(X.stand=='R',1,-1); X['z']=X.plate_z; X['v']=X.release_speed; X['ad']=ours.point(X,X.timing.values) if o else X.attack_direction
    X['mx']=1.23*X.bat_speed+.2116*.92*X.release_speed; X['x']=(X.launch_speed/X.mx).astype(float); X['EV']=X.launch_speed.astype(float); X['LA']=X.launch_angle.astype(float); X['b']=X.u.map(b); X['a']=X.u.map(a); X['dv']=X.bat_speed.astype(float)-X.b; X['sq']=100.*(X.x>=.8); X['hh']=100.*(X.EV>=95); return X[X.a.notna()&X.ad.notna()]
def sl(X,ys,w=None):
    "a mph between hitters, path held, hitters weighted by balls: slope, error"
    q=X.groupby('u')[ys+['b','a']].mean(); n=X.groupby('u').size(); A=np.c_[q.b-q.b.mean(),q.a-q.a.mean(),np.ones(len(q))]; W=n.values.astype(float); G=np.linalg.inv((A*W[:,None]).T@A); B=G@(A*W[:,None]).T@q[ys].values; r=q[ys].values-A@B; return B[0],np.sqrt(np.einsum('i,ij->j',(W*(G@A.T)[0])**2,r*r))
def go(n,X,mlb):
    b=X.groupby('u').b.first(); c=b.quantile([1/3,2/3]).values; th=np.digitize(X.b,c); print('=====',n,len(b),'hitters,',len(X),'balls; usual bat speed sd %.2f, thirds'%b.std(),F([X.b[th==k].mean() for k in range(3)])); cd=['c%d'%i for i in range(len(C))]
    for i,k in enumerate(C): X[cd[i]]=100.*(X.x<k)
    print(' balls under a share of',F(C,'%.2f')); [print('  ',l,F([X[z][th==k].mean() for z in cd]),'| mean share %.3f, exit speed %.1f, squared up %.1f, 95+ %.1f'%(X.x[th==k].mean(),X.EV[th==k].mean(),X.sq[th==k].mean(),X.hh[th==k].mean())) for k,l in enumerate(('slow  ','middle','fast  '))]
    s,e=sl(X,cd); print('   a mph   ',F(s,'%+.2f'),'(err %.2f)'%e.mean()); s,e=sl(X,['EV','sq','hh','x']); print('   a mph: exit speed %+.2f±%.2f squared up %+.2f±%.2f 95+ %+.2f±%.2f share, points %+.2f'%(s[0],e[0],s[1],e[1],s[2],e[2],100*s[3]))
    m=X[['x']].assign(v=X.x); 
    def part(l,ms,ls): 
        o=[(sl(X[q],['EV','sq','x','hh']),q.mean(),X.sq[q].mean(),X.EV[q].mean()) if q.sum()>1500 else None for q in ms]; print('  by',l,'(',' | '.join(ls),')'); [print('     %-11s'%a,' | '.join('.' if v is None else f(v) for v in o)) for a,f in (('share, %',lambda v:'%.0f'%(100*v[1])),('squared up',lambda v:'%.0f'%v[2]),('EV',lambda v:'%.1f'%v[3]),('EV a mph',lambda v:'%+.2f±%.2f'%(v[0][0][0],v[0][1][0])),('sq a mph',lambda v:'%+.2f±%.2f'%(v[0][0][1],v[0][1][1])),('share a mph',lambda v:'%+.2f'%(100*v[0][0][2])))]
    part('kind',[X.g==k for k in range(3)],['fast','break','change']); E=[-91,-20,-10,0,10,20,91]; part('direction, fastballs',[(X.g==0)&X.ad.between(E[i],E[i+1]) for i in range(6)],['<-20','-10','0','10','20','late']); part('direction, slow',[(X.g>0)&X.ad.between(E[i],E[i+1]) for i in range(6)],['<-20','-10','0','10','20','late'])
    L=[-91,-20,0,10,25,40,91]; part('launch',[X.LA.between(L[i],L[i+1]-.01) for i in range(6)],['<-20','-20-0','0-10','10-25','25-40','40+'])
    s,e=sl(X.assign(**{'l%d'%i:100.*X.LA.between(L[i],L[i+1]-.01) for i in range(6)}),['l%d'%i for i in range(6)]); print('   launch mix a mph, points',F(s,'%+.2f'))
    e=[-99,-8,-5,-3,-1,1,3,5,8,99]; k=np.digitize(X.dv,e)-1; print('  by the swing s own mph over the usual (-8 -5 -3 -1 1 3 5 8): share',F([100*(k==i).mean() for i in range(9)],'%.0f'),'| squared up',F([X.sq[k==i].mean() for i in range(9)],'%.0f'),'| EV',F([X.EV[k==i].mean() for i in range(9)]))
    q=X[X.dv.between(-8,5)]; u=q.dv-q.groupby('u').dv.transform('mean'); print('   own mph, -8 to 5: '+', '.join('%s %+.2f'%(v,(u*q[v]).sum()/(u*u).sum()) for v in ('EV','sq','hh')))
def year(X):
    "one hitter, year to year, angle held, halves crossed"
    X=X.assign(h=pd.factorize(X.game_pk)[0]%2,yr=X.u.str[:4].astype(int)); V=['EV','sq','x']+['c%d'%i for i in range(len(C))]; X['bs']=X.bat_speed.astype(float); q=X.groupby(['batter','yr','h'])[V+['bs']].mean().join(X.groupby(['batter','yr','h']).a.mean()).unstack(); 
    q.columns=[v+str(g) for v,g in q.columns]; q=q.dropna().reset_index(); j=q.merge(q.assign(yr=q.yr-1),on=['batter','yr'],suffixes=('','_n')); D={v+g:(lambda d:d-d.groupby(j.yr).transform('mean'))(j[v+g+'_n']-j[v+g]) for v in V+['bs','a'] for g in '01'}; D=pd.DataFrame(D)
    def f(d): c=lambda x,y:((d[x+'0']*d[y+'1']).mean()+(d[x+'1']*d[y+'0']).mean())/2; G=[[c('bs','bs'),c('bs','a')],[c('a','bs'),(d.a0**2).mean()]]; return np.array([np.linalg.solve(G,[c('bs',v),c('a',v)])[0] for v in V])
    r=np.random.default_rng(3); B=np.array([f(D.iloc[r.integers(0,len(D),len(D))]) for _ in range(150)]).std(0); s=f(D); print('  one hitter, year to year (%d): EV %+.2f±%.2f squared up %+.2f±%.2f share %+.2f±%.2f'%(len(D),s[0],B[0],s[1],B[1],100*s[2],100*B[2]),'| under a share of',F(s[3:],'%+.2f'),'(err',F(B[3:],'%.2f')+')')
if __name__=='__main__':
    c='/root/w/p1.pkl'; X=pd.read_pickle(c) if os.path.exists(c) else tab(pd.read_pickle(sys.argv[1])); X.to_pickle(c); go('MLB',X,1); year(X)
    for a in sys.argv[2:]:
        n,x=a.split('='); d=x.split(',')
        with Pool(4) as P: D=pd.concat(P.map(H.one,[f for k in d for f in sorted(glob.glob(k+'/pitches-*'))]),ignore_index=True)
        go(n,tab(D,d),0)
