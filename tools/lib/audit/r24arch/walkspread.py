# Why pitchers' walks spread wider than MLB's: the true spread between pitchers (even against odd games) of where they throw, and of what it costs. state.md 526a.   python3 -I walkspread.py HE.pkl DIR,DIR.. (each group of seasons a line)
import pandas as pd,numpy as np,glob,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from multiprocessing import Pool; import homeedge as H
def prep(D):
    D=D[D.plate_x.notna()&D.plate_z.notna()].copy(); D['t']=D.pitch_type.replace({'KC':'CU'}); D=D[D.t.isin(['FF','SI','FC','SL','ST','CU','CH','FS'])]; D['c']=D.balls*3+D.strikes.clip(upper=2); D['x']=D.plate_x*np.where(D.p_throws=='R',-1,1); D['same']=(D.stand==D.p_throws).astype(int)
    D['g']=(pd.factorize(D.game_pk)[0]%2); D['z']=D.plate_z; D['u']=D.pitcher.astype(str)+'|'+D.y.astype(str); D['cell']=pd.cut(D.plate_z,np.r_[-9,np.arange(.2,4.9,.3),12],labels=False)*100+pd.cut(D.plate_x.abs(),np.r_[-1,np.arange(.2,2.5,.2),12],labels=False); return D
def true(D,v,lo=400):
    n=D.groupby('u').size(); D=D[D.u.isin(n[n>lo].index)]; q=D.groupby(['u','g'])[v].mean().unstack().dropna(); q=q-q.mean(); return np.sqrt(max(0,np.cov(q[0],q[1])[0,1])),len(q)
if __name__=='__main__':
    with Pool(4) as P: Os=[(x.rstrip('/').split('/')[-1],prep(pd.concat(P.map(H.one,[p for q in x.split(',') for p in sorted(glob.glob(q+'/pitches-*'))])))) for x in sys.argv[2:]]
    M=prep(pd.read_pickle(sys.argv[1])); ball=M.assign(b=M.description.isin(['ball','blocked_ball','hit_by_pitch'])).groupby([pd.cut(M.c%3,[-1,0,1,2],labels=False),'cell']).b.mean(); 
    for n,D in [('MLB %d'%y,M[M.y==y]) for y in (2024,2025,2026)]+Os:
        D=D.copy(); D['b']=D.description.isin(['ball','blocked_ball','hit_by_pitch'])*100.; D['xb']=100*ball.reindex(pd.MultiIndex.from_arrays([D.c%3,D.cell])).values; D=D[D.xb.notna()]; D['iz']=100.*((abs(D.plate_x)<.83)&D.plate_z.between(1.6,3.5)); D['rest']=D.b-D.xb
        k=['t','same','c']; 
        for v in ('xb','x','z'): D[v+'0']=D[v]-D.groupby(k)[v].transform('mean')
        # each pitcher's own middle by type and side; the spread of throws round it
        mid=lambda v:D[v+'0'].groupby([D.u,D.t,D.same,D.g]).transform('mean'); D['ax']=D.x0-mid('x'); D['az']=D.z0-mid('z'); D['vx']=D.ax**2; D['vz']=D.az**2; r=[]
        for v in ('b','xb','xb0','rest','iz','x0','z0'): s,m=true(D,v); r.append('%s %.2f'%(v,s))
        for v in ('vx','vz'): s,m=true(D,v); r.append('%s %.3f of %.2f (%.0f %%)'%(v,s,D[v].mean(),100*s/D[v].mean()))
        w=D.groupby('u').agg(n=('b','size'),xb=('xb0','mean'),vx=('vx','mean'),vz=('vz','mean'),x=('x0','mean'),z=('z0','mean')); w=w[w.n>400]; c=w.corr().xb
        print(n,m,'pitchers | true sd: '+', '.join(r),'| tie of a pitcher\'s balls by place with: spread across %.2f, spread up and down %.2f, middle across %.2f, middle height %.2f, spread across with spread up and down %.2f'%(c.vx,c.vz,c.x,c.z,w.vx.corr(w.vz)))
        T=[]
        for t in ('FF','SI','SL','CH','CU'):
            d=D[D.t==t]; h,_=true(d,'x0',150); u,_=true(d,'z0',150); a,_=true(d,'vx',150); e,_=true(d,'vz',150); T.append('%s %.2f %.2f, %.0f%% %.0f%%'%(t,h,u,100*a/d.vx.mean(),100*e/d.vz.mean()))
        print('   by type, true sd of his middle across, height (ft); of his spread across, up and down (% of the mean):',' | '.join(T))
