# 7b2u3: loads Savant's running-game tables (no names kept) and small fits.
import pandas as pd,numpy as np
Y=(2024,2025,2026); D='/root/w/sv/'
def tab(kind,b,m='All',y=None):
    r=[]
    for q in ([y] if y else Y):
        d=pd.read_csv(D+'%s-%s-%d%s.csv'%(kind,b,q,'-'+m if m else ''),encoding='utf-8-sig').drop(columns=['player_name','team_name'],errors='ignore'); d['y']=q; r.append(d)
    d=pd.concat(r,ignore_index=True).rename(columns=dict(player_id='id',r_primary_lead='L1',r_secondary_lead='L2',r_sec_minus_prim_lead='G',r_primary_lead_sbx='T1',r_secondary_lead_sbx='T2',r_sec_minus_prim_lead_sbx='TG'))
    return d
def speeds():
    s={}
    for q in Y:
        a=pd.read_csv('/root/w/sprint-%d.csv'%q,encoding='utf-8-sig')
        for i,v in zip(a.player_id,a.sprint_speed): s[int(i),q]=v
    return s
SP=speeds()
def speed(i,y):
    for q in (y,y-1,y+1,y-2,y+2):
        if (i,q) in SP: return SP[i,q]
    return np.nan
pc=lambda x,f='%.1f':' '.join(f%q for q in np.nanpercentile(x,[10,50,90]))
def wcorr(a,b,w): a=a-np.average(a,weights=w); b=b-np.average(b,weights=w); return (w*a*b).sum()/np.sqrt((w*a*a).sum()*(w*b*b).sum())
