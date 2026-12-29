# 7b2y: Savant's tracked plays (start, where he met it, feet, way, its own chance of an out) joined to MLB's rows: same season, month, fielder, position, batter's side, hit or not, exit speed in whole mph, home or away; kept only where one answers to one (7b2f's join). Also our ball's time on the ground, fitted on our own plays, laid on both. Writes /root/w/j645.pkl, /root/w/g645.pkl (ours).   python3 -I -W ignore join645.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib645 import *
import glob
from multiprocessing import Pool
K=dict(year='y',api_game_date_month_mm='mo',target_mlb_id='fid',target_id='pos',resp_bat_side='stand',is_hit_into_play_basehit='hit',is_hit_into_play_field_error='jerr',intercept_fielder_starting_position_x='sx',intercept_fielder_starting_position_y='sy',intercept_point_x='ix',intercept_point_y='iy',intercept_direction_group='way',adj_estimated_success_rate='esr',intercept_point_distance_for_fielder='ft',h_launch_speed='mph',is_home_fld='home')
def one(f): return pd.DataFrame([{K[k]:x.get(k) for k in K} for x in json.load(open(f))])
def feats(g,x0,y0,sx,sy,ph,pos):
    """length to first, the time our clock leaves him, the angle between his run and the throw to first"""
    g['d1']=np.hypot(x0-63.64,y0-63.64); r=np.hypot(x0,y0); g['r']=r
    g['tm']=tm(r,g.ev0,g.la); g['need']=pos.map(XF)+.05+g.d1/(pos.map(ARM)*1.46667*B0); g['left']=ph-g.tm; g['slack']=ph-g.tm-g.need
    gx,gy=x0-sx,y0-sy; hx,hy=63.64-x0,63.64-y0; g['ang']=np.degrees(np.arccos(np.clip((gx*hx+gy*hy)/np.maximum(1e-6,np.hypot(gx,gy)*np.hypot(hx,hy)),-1,1))); return g
B0=None; W=None
def basis(r,ev,la): r,ev,la=[np.asarray(v,float) for v in (r,ev,la)]; u=r/(ev*1.46667); q=np.clip(la,-60,10); return np.c_[np.ones(len(u)),u,u*u,u*u*u,q/30,(q/30)**2,u*q/30,u*(q/30)**2]
def tm(r,ev,la): return basis(r,ev,la)@W
if __name__=='__main__':
    src=open(os.path.dirname(os.path.abspath(__file__))+'/../../../../js/core/tune.js').read(); B0=float(re.search(r'throwShort:\s*([\d.]+)',src)[1]); print('throwShort',B0)
    o=ours(); g=o[o.k0.eq('g')].copy(); P=np.array(g.p.tolist(),float); S=np.array(g.st.tolist(),float); r=np.hypot(P[:,0],P[:,1]); ok=(r>20)&(g.ev0>40).values
    A=basis(r[ok],g.ev0[ok],g.la[ok]); W=np.linalg.lstsq(A,g.t[ok].values,rcond=None)[0]; e=g.t[ok].values-A@W; print("our ball's time on the ground, fitted on %d of our plays: left over %.3f s; by exit speed %s"%(ok.sum(),e.std(),pd.Series(e).groupby(pd.cut(g.ev0[ok].values,[40,60,70,80,90,100,125])).mean().round(3).tolist()))
    g=feats(g,P[:,0],P[:,1],S[:,0],S[:,1],g.tb,g.pos); g['ix'],g['iy'],g['sx'],g['sy']=P[:,0],P[:,1],S[:,0],S[:,1]; g['ft']=np.hypot(P[:,0]-S[:,0],P[:,1]-S[:,1]); g.to_pickle('/root/w/g645.pkl')
    with Pool(4) as p: a=pd.concat(p.map(one,sorted(glob.glob('/root/w/oaa/*.json')),chunksize=4),ignore_index=True)
    for c in a.columns.difference(['stand','way']): a[c]=pd.to_numeric(a[c],errors='coerce')
    b=mlb(); b['mo']=b.game_date.str[5:7].astype(int); b['mph']=np.floor(b.ev0+.5); b['home']=(b.h==0)*1; b['hit']=b.hit*1; q=b[b.pos.between(3,9)&~b.hr&b.mph.notna()]; key='y mo fid pos stand hit mph home'.split()
    u=lambda d:d[~d.duplicated(key,keep=False)]; j=u(q).merge(u(a),on=key,how='inner'); j['ix']+=7; j['iy']-=6.5; j['sx']+=7; j['sy']-=6.5
    n=q.assign(z=q.k.fillna('no error')+q.air.map({True:' air',False:' ground'})).groupby('z').size(); m=j.assign(z=j.k.fillna('no error')+j.air.map({True:' air',False:' ground'})).groupby('z').size(); print('joined, of 100:',(100*m/n).round(0).to_dict())
    f=j[j.k.eq('first')]; print("Savant's own error mark on plays whose first out an error lost: %.2f; on the rest %.4f"%(f.jerr.mean(),j[~j.k.eq('first')].jerr.mean()))
    j=feats(j,j.ix,j.iy,j.sx,j.sy,j.hp_to_1b,j.pos); j.to_pickle('/root/w/j645.pkl'); print(len(j)); np.save('/root/w/W.npy',np.r_[B0,W])
