# On the same places: do our hitters swing and our umpires call as MLB's? By height, by side and by distance from the edge (state.md 524a).   python3 -I habits.py HE.pkl DIR..
import pandas as pd,numpy as np,glob,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from multiprocessing import Pool; import homeedge as H
if __name__=='__main__':
    with Pool(4) as P: O=pd.concat(P.map(H.one,[p for x in sys.argv[2:] for p in sorted(glob.glob(x+'/pitches-*'))])).reset_index(drop=True)
    M=pd.read_pickle(sys.argv[1]); R=[]
    for D in (M,O): D['sw']=D.swing.eq(1).astype(float); D['s']=D.strikes.clip(upper=2); D['t']=D.pitch_type.replace({'KC':'CU'}); D['g']=np.where(D.t.isin(['FF','SI','FC']),'fast',np.where(D.t.isin(['CH','FS']),'change','break')); R.append(D)
    M,O=R; ov=lambda D:D[abs(D.plate_x)<.83]
    hb=[(0,.6),(.6,.9),(.9,1.2),(1.2,1.5),(1.5,1.8),(1.8,2.2),(2.2,2.8),(2.8,3.2),(3.2,3.5),(3.5,3.8),(3.8,4.2)]
    print('swing % over the plate by height, ft (MLB/ours)'); T=[]
    for D in (M,O): v=ov(D); T.append((100*v.groupby(['g','s',pd.cut(v.plate_z,[x for x,_ in hb]+[4.2],labels=False)]).sw.mean()).unstack())
    for k in T[0].index: print(' ',*k,'strikes',' '.join('%.1f:%.0f/%.0f'%(hb[i][0],T[0].loc[k,i],T[1].loc[k,i]) for i in range(len(hb))))
    print('called strike % on takes by inches from the edge (- inside), MLB 2024/2025/2026/ours'); eb=[(-6,-4),(-4,-3),(-3,-2),(-2,-1),(-1,0),(0,1),(1,2),(2,3),(3,5)]
    for a,b in eb: print('  %d:%d '%(a,b),'/'.join('%.0f'%(100*d[(d['take'])&(d.e>a)&(d.e<=b)].cs.mean()) for d in (M[M.y==2024],M[M.y==2025],M[M.y==2026],O)))
    mid=lambda D:(D.sz_top+D.sz_bot)/2; 
    for n,f in (('low edge',lambda D:(mid(D)-D.plate_z-(D.sz_top-D.sz_bot)/2-.12)*12),('high edge',lambda D:(D.plate_z-mid(D)-(D.sz_top-D.sz_bot)/2-.12)*12),('side edge',lambda D:(abs(D.plate_x)-.95)*12)):
        r=[]
        for D in (M,O): T=D[D['take']&D.sz_top.gt(0)]; T=T[abs(T.plate_x)<.6] if n!='side edge' else T[abs(T.plate_z-mid(T))<.5]; e=f(T); r.append([100*T.cs[(e>a)&(e<=b)].mean() for a,b in eb])
        print(' ',n,' '.join('%d:%.0f/%.0f'%(a[0],x,y) for a,x,y in zip(eb,*r)))
    q=[]; 
    for D in (M,O): D['c']=pd.cut(D.plate_z,[-9,.3,.6,.9,1.2,1.5,1.8,2.2,2.8,3.2,3.5,3.8,4.2,9],labels=False)*20+pd.cut(D.plate_x.abs(),[-1,.3,.6,.83,1.1,1.4,1.8,9],labels=False); q.append(D[~D.c.isna()])
    m,o=q; k=['t','s','c']; a=m.groupby(k).agg(n=('sw','size'),sw=('sw','mean')); b=o.groupby(k).agg(n=('sw','size'),sw=('sw','mean')); j=a.join(b,rsuffix='o').dropna(); j=j[(j.n>50)&(j.no>20)]; z=(j.index.get_level_values('c')//20); lab=np.where(z<=3,'below 1.5 ft',np.where(z>=9,'above 3.5','between')); print('ours less MLB\'s swing % on our own places:',{l:round(100*((j.swo-j.sw)*j.no)[lab==l].sum()/j.no[lab==l].sum(),2) for l in np.unique(lab)},'by type low',{t:round(100*((j.swo-j.sw)*j.no)[(lab=='below 1.5 ft')&(j.index.get_level_values('t')==t)].sum()/j.no[(lab=='below 1.5 ft')&(j.index.get_level_values('t')==t)].sum(),1) for t in ('FF','SI','FC','SL','ST','CU','CH','FS')},'low, by strikes',{s:round(100*((j.swo-j.sw)*j.no)[(lab=='below 1.5 ft')&(j.index.get_level_values('s')==s)].sum()/j.no[(lab=='below 1.5 ft')&(j.index.get_level_values('s')==s)].sum(),1) for s in (0,1,2)})
    p=O[O.pa]; print('ours k %.2f bb %.2f'%(100*p.k.mean(),100*p.ev.eq('walk').mean()))
