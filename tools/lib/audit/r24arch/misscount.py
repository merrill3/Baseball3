# Misses a swing by strikes, type and place: is the gap to MLB in the place, the type or the count itself? (state.md 526a)   python3 -I misscount.py HE.pkl DIR..
import pandas as pd,numpy as np,glob,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from multiprocessing import Pool; import homeedge as H
if __name__=='__main__':
    with Pool(4) as P: O=pd.concat(P.map(H.one,[p for x in sys.argv[2:] for p in sorted(glob.glob(x+'/pitches-*'))]))
    M=pd.read_pickle(sys.argv[1]); R=[]
    for n,D in (('MLB',M),('ours',O)):
        D=D[D.swing.eq(1)&~D.description.str.contains('bunt',na=False)].copy(); D['s']=D.strikes.clip(upper=2); D['t']=D.pitch_type.replace({'KC':'CU'}); D=D[D.t.isin(['FF','SI','FC','SL','ST','CU','CH','FS'])]; D['wh']=D.whiff.eq(1).astype(float); D['ft']=D.description.eq('foul_tip'); D['fo']=D.description.str.startswith('foul',na=False)&~D.ft; D['side']=(D.stand==D.p_throws).astype(int)
        D['g']=np.where(D.t.isin(['FF','SI','FC']),'fast',np.where(D.t.isin(['CH','FS']),'change','break')); D['iz']=(abs(D.plate_x)<.83)&D.plate_z.between(1.6,3.5)
        print(n,'swing outcomes % by strikes:',{s:{k:round(100*v,1) for k,v in (('miss',q.wh.mean()),('foul tip',q.ft.mean()),('tip counted a miss',(q.ft&q.wh.eq(1)).mean()),('foul',q.fo.mean()),('swings in zone',q.iz.mean()))} for s,q in D.groupby('s')}); R.append(D)
    if 1: print('MLB by year miss % by strikes',(100*R[0].groupby(['y','s']).wh.mean()).round(1).unstack().to_string().replace('\n',' | '))
    print('miss % by type, strikes 0/1/2, MLB ; ours'); 
    for t in ['FF','SI','FC','SL','ST','CU','CH','FS']: print(' ',t,*(' '.join('%.1f'%(100*D[(D.t==t)&(D.s==s)].wh.mean()) for s in (0,1,2))+(' ;' if D is R[0] else '') for D in R))
    zb=[-9,.6,1.2,1.6,2.2,2.9,3.5,4,9]; xb=[-1,.4,.83,1.2,9]
    for D in R: D['c']=pd.cut(D.plate_z,zb,labels=False)*10+pd.cut(D.plate_x.abs(),xb,labels=False)
    m,o=R; K=['t','s','side','c']; a=m.groupby(K).agg(n=('wh','size'),w=('wh','mean')); b=o.groupby(K).agg(n=('wh','size'),w=('wh','mean')); j=a.join(b,rsuffix='o').dropna(); j=j[(j.n>40)&(j.no>8)].reset_index()
    for s in (0,1,2):
        q=j[j.s==s]; print('strikes',s,': ours %.1f MLB %.1f | MLB rates on our swings %.1f (so same place and type: %+.1f, where we swing: %+.1f)'%(100*(q.wo*q.no).sum()/q.no.sum(),100*(q.w*q.n).sum()/q.n.sum(),100*(q.w*q.no).sum()/q.no.sum(),100*((q.wo-q.w)*q.no).sum()/q.no.sum(),100*((q.w*q.no).sum()/q.no.sum()-(q.w*q.n).sum()/q.n.sum())))
    print('same place and type, ours less MLB, by height row (ft from) x strikes'); 
    for g in ('fast','break','change'):
        T=j[j.t.isin({'fast':['FF','SI','FC'],'break':['SL','ST','CU'],'change':['CH','FS']}[g])].copy(); T['r']=T.c//10; T['d']=(T.wo-T.w)*T.no; q=T.groupby(['s','r'])[['d','no']].sum(); q=(100*q.d/q.no).unstack().round(1); q.columns=[zb[int(i)] if i else 'low' for i in q.columns]; print(g); print(q.to_string())
    k=['t','side','c']
    for n,D in zip(('MLB','ours'),R):
        w=D[D.s==2].groupby(k).size().rename('n2'); r=[]
        for s in (0,1,2): u=D[D.s==s].groupby(k).wh.mean().rename('u'); v=pd.concat([w,u],axis=1).dropna(); r.append(100*(v.u*v.n2).sum()/v.n2.sum())
        print('%s miss %% at 0/1/2 strikes on the SAME places (two-strike swings\' mix): %.1f %.1f %.1f'%(n,*r))
    if m.bat_speed.notna().sum()>1e5: b=m[m.bat_speed>50]; print('MLB swing by strikes: bat speed, swing length, attack angle',b.groupby('s')[['bat_speed','swing_length','attack_angle']].mean().round(2).to_string().replace('\n',' | ')); b=o[o.bat_speed.gt(50)]; print('ours',b.groupby('s')[['bat_speed']].mean().round(2).to_string().replace('\n',' | ') if len(b) else 'none')
