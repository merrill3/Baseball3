# checker's own reader for 757 (rows lens). Counts only. python3 -I -B -W ignore load.py
import os,glob,numpy as np,pandas as pd
from multiprocessing import Pool
W='/root/w'; OUT=os.path.dirname(os.path.abspath(__file__))
COLS=['game_pk','game_year','at_bat_number','pitch_number','batter','des','description','stand','home_team','launch_speed','launch_angle',
      'intercept_ball_minus_batter_pos_y_inches','plate_x','plate_z','release_speed','bat_speed','attack_angle','attack_direction','strikes','pitch_type']
def rd(a):
    f,res=a
    d=pd.read_csv(f,usecols=COLS,encoding='utf-8-sig',low_memory=False)
    d['bunt']=d['des'].astype(str).str.contains('bunt',case=False,na=False); d=d.drop(columns='des')   # des read only for this flag, dropped at once
    d['res']=res; d['forder']=np.arange(len(d)); return d
if __name__=='__main__':
    parts=[]; nf=[]
    with Pool(2) as P:
        for res,k in ((2,'bip'),(1,'foul'),(0,'miss')):
            fs=sorted(glob.glob('%s/%s/%s-*.csv'%(W,k,k))); nf.append(len(fs))
            L=P.map(rd,[(f,res) for f in fs]); d=pd.concat(L,ignore_index=True)
            # is each file's row order a canonical sort? (count of files whose game order of first appearance is monotone)
            mono=0; strict=0
            for x in L:
                g=pd.unique(x.game_pk); mono+=int(np.all(np.diff(g)>0) or np.all(np.diff(g)<0))
                key=x.game_pk.values.astype(np.int64)*1000000+x.at_bat_number.values.astype(np.int64)*100+x.pitch_number.values.astype(np.int64)
                strict+=int(np.all(np.diff(key)>0) or np.all(np.diff(key)<0))
            print(k,'files',len(fs),'rows',len(d),'| files whose games come in sorted order of their number:',mono,'| files wholly sorted by game, at bat, pitch:',strict)
            n0=len(d); d=d.drop_duplicates(['game_pk','at_bat_number','pitch_number']); print('  duplicates dropped',n0-len(d))
            if res==2: print('  bunts dropped',int(d.bunt.sum())); d=d[~d.bunt]
            elif res==1: n1=len(d); d=d[d.description=='foul']; print('  rows not plain fouls dropped',n1-len(d))
            parts.append(d)
    d=pd.concat(parts,ignore_index=True); n0=len(d); d=d.drop_duplicates(['game_pk','at_bat_number','pitch_number']); print('across files duplicates dropped',n0-len(d))
    n0=len(d); d=d[d.home_team!='COL'].reset_index(drop=True); print('Denver home rows dropped',n0-len(d),'| swings kept',len(d))
    R=(d.stand=='R').values; pt=d.pitch_type.fillna('').replace({'KC':'CU','CS':'CU','SV':'ST'})
    kind=np.where(pt.isin(['FF','SI','FC']),0,np.where(pt.isin(['CH','FS','FO','SC']),2,1))
    gpk=d.game_pk.values.astype(np.int64); ug,gm=np.unique(gpk,return_inverse=True)   # game index in sorted order of the number (not order of appearance)
    ub,who=np.unique(d.batter.values,return_inverse=True)
    m=pd.DataFrame(dict(y=d.game_year.astype(int).values,gm=gm.astype(np.int32),odd=(gpk%2).astype(np.int8),unit=(who*2+R).astype(np.int32),kind=kind.astype(np.int8),
        mph=d.release_speed.values,ins=d.plate_x.values*np.where(R,-1.,1.),z=d.plate_z.values,bs=d.bat_speed.values,dep=d.intercept_ball_minus_batter_pos_y_inches.values,
        aa=d.attack_angle.values,ad=-d.attack_direction.values,la=d.launch_angle.values,ev=d.launch_speed.values,st=d.strikes.values,res=d.res.values.astype(np.int8)))
    m.to_pickle(OUT+'/m.pkl')
    print('swings',len(m),'| of 100 missed, foul, fair',*('%.1f'%(100*(m.res==j).mean()) for j in (0,1,2)),'| fouls with no launch of 100 %.1f'%(100*m.la[m.res==1].isna().mean()),'| games a year',*(m.gm[m.y==y].nunique() for y in (2024,2025,2026)))
    print('game year against the odd flag: games judged',m.gm[(m.y==2026)|(m.odd==1)].nunique(),'input',m.gm[(m.y<2026)&(m.odd==0)].nunique())
