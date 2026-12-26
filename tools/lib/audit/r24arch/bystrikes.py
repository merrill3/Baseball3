# MLB vs ours by strikes, same places (two-strike mix): miss, fouls, late/early (attack_direction), bat speed by type group
import pandas as pd,numpy as np,glob,sys; sys.path.insert(0,__file__.rsplit('/',1)[0]); from multiprocessing import Pool; import homeedge as H
S=sys.argv[1]  # a folder with he.pkl and ec/hu-36?
if __name__=='__main__':
    with Pool(4) as P: O=pd.concat(P.map(H.one,glob.glob(S+'/ec/hu-36[12]/pitches-*')))
    M=pd.read_pickle(S+'/he.pkl')
    for n,D in (('MLB',M),('ours',O)):
        D=D[D.swing.eq(1)&~D.description.str.contains('bunt',na=False)].copy(); D['s']=D.strikes.clip(upper=2); D['t']=D.pitch_type.replace({'KC':'CU'}); D['g']=np.where(D.t.isin(['FF','SI','FC']),'fast',np.where(D.t.isin(['CH','FS']),'change',np.where(D.t.isin(['SL','ST','CU']),'break','x'))); D['wh']=100.*D.whiff.eq(1); D['fo']=np.where(D.wh>0,np.nan,100.*D.description.eq('foul')); D['hh']=np.where(D.launch_speed.notna()&D.description.str.startswith('hit_into',na=False),100.*(D.launch_speed>=95),np.nan); D['h']=np.where(D.description.str.startswith('hit_into',na=False),D.w,np.nan)*1.; D['bs']=D.bat_speed.where(D.bat_speed>50); D['ad']=D.attack_direction.where(D.bat_speed>50)*np.where(D.stand=='R',1,1); D['c']=pd.cut(D.plate_z,[-9,.6,1.2,1.6,2.2,2.9,3.5,9],labels=False)*10+pd.cut(D.plate_x*np.where(D.stand=='R',1,-1),[-9,-1.2,-.83,-.3,.3,.83,1.2,9],labels=False)
        for g in ('fast','break','change'):
            q=D[D.g==g]; w=q[q.s==2].groupby(['t','c']).size(); r=[]
            for v in ('wh','fo','hh','h','bs','ad'):
                u=[]; 
                for s in (0,1,2): a=q[q.s==s].groupby(['t','c'])[v].mean(); z=pd.concat([w.rename('w'),a.rename('a')],axis=1).dropna(); u.append((z.w*z.a).sum()/z.w.sum())
                r.append('%s %s'%({'wh':'miss','fo':'foul a contact','hh':'95+ a ball in play','h':'woba bip','bs':'bat speed','ad':'attack direction'}[v],' '.join(('%.3f' if v=='h' else '%.1f')%x for x in u)))
            print(n.ljust(4),g.ljust(6),' | '.join(r))
