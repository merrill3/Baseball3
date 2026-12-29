# 7b2z part 2: what a runner-season has beside its leans: sprint speed, age, position, Savant's extra-base and steal runs a chance, leads, times on base.
import pandas as pd,numpy as np,json
def meas():
    o=pd.concat([pd.read_csv('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig').assign(y=y) for y in (2024,2025,2026)]).rename(columns={'player_id':'who'}).drop_duplicates(['who','y']).set_index(['who','y'])[['sprint_speed','age','position','competitive_runs']].rename(columns=dict(sprint_speed='speed'))
    b=pd.read_csv('/root/w/br2/xb.csv',encoding='utf-8-sig').rename(columns={'player_id':'who','start_year':'y'}).groupby(['who','y'])[['runner_runs_XB','runner_runs_SBX','N_runner_moved_XB','N_runner_moved_SBX','runner_runs_tot']].sum(); o['xb']=(b.runner_runs_XB/b.N_runner_moved_XB); o['sbx']=(b.runner_runs_SBX/b.N_runner_moved_SBX.where(b.N_runner_moved_SBX>0)); o['tot']=b.runner_runs_tot
    for nm,f in (('1','2B-Hold'),('2','3B-Hold')):
        L=[]
        for y in (2024,2025,2026): t=open('/root/w/lead/lead-%d-%s.html'%(y,f)).read(); L.append(pd.DataFrame(json.JSONDecoder().raw_decode(t[t.find('const data = [')+13:])[0]).assign(y=y))
        L=pd.concat(L).rename(columns={'entity_id':'who'}); 
        for c,n in (('r_primary_lead','lead'),('r_sec_minus_prim_lead','gain')): z=L.assign(s=pd.to_numeric(L[c])).dropna(subset=['s']); z['ws']=z.s*z.n_init; g=z.groupby(['who','y'])[['ws','n_init']].sum(); o[n+nm]=(g.ws/g.n_init).where(g.n_init>=(20 if nm=='1' else 10)); o['n'+nm]=g.n_init
    W=pd.read_pickle('/root/w/who.pkl'); M=pd.read_pickle('/root/w/ids.pkl'); W['pa']=((W.gid!=W.gid.shift())|(W.inn!=W.inn.shift())|(W.h!=W.h.shift())|(W.bat!=W.bat.shift())|(W.bend.shift()!=-1)).cumsum()
    s=pd.concat([W.loc[W['w%d'%k]!='',['gid','inn','w%d'%k,'y']].set_axis(['gid','inn','w','y'],axis=1) for k in (1,2,3)]).drop_duplicates(); s['who']=s.w.map(M); o['times']=s[s.who.notna()].astype({'who':int}).groupby(['who','y']).size(); return o
XN=dict(speed='sprint speed',age='age',xb='extra-base runs',sbx='steal runs',lead1='lead off first',gain1='... its gain',lead2='lead off second',gain2='... its gain',times='times on base')
if __name__=='__main__':
    o=meas(); print('of one season with the next (a measure\'s own steadiness), and how many'); 
    for c,n in XN.items(): u=o[c].unstack(); a=pd.concat([u[[y,y+1]].dropna().set_axis(['a','b'],axis=1) for y in (2024,2025)]); print('  %-18s %.2f (%d) | seasons known %d, middle %.2f, sd %.2f'%(n,a.corr().iloc[0,1],len(a),o[c].notna().sum(),o[c].median(),o[c].std()))
