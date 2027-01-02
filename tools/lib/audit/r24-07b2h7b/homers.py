import sys,os; H=os.environ['H6']; sys.path.insert(0,H); import lib6; from lib6 import *; assert lib6.HERE==H; lib6.IN[:]=lib6.IN+['h0','tn']
K=['game_pk','at_bat_number']; d=mlb(88,col=False); d=d[d.la0>=14].reset_index(drop=True); P=pd.read_pickle(TMP+'/place.pkl')[K+['plate_z']].astype({'game_pk':int,'at_bat_number':int}); d['pz']=d[K].astype(int).merge(P,how='left',on=K).plate_z.values
TI=float(sys.argv[1]) if len(sys.argv)>1 else d.swing_path_tilt.mean(); tot={2024:123045,2025:123657,2026:123022}; DB=[-45,-30,-15,0,15,30,45.1]
for nm,lev,h,e,fo in (('i today',{},0,0,''),('ii own height',{},1,0,''),('iii m 1',{'BALL.bend.m':1.},0,0,''),('iv axis turned',{'BALL.bend.m':1.},0,1,''),('v undercut turned',{'BALL.bend.m':1.},0,1,'under')):
    os.environ['FORM']=fo; H_=[]
    for s in (41,42,43): x=draws(d,s).assign(h0=d.pz.fillna(3.) if h else 3.,tn=(d.swing_path_tilt-TI).fillna(0.) if e else 0.); H_.append(100*(fly(x,'hb',levers=lev,seed=s).hrs-d.hr))
    X=sum(H_)/3; r=np.array([[z[d.y==y].sum()/tot[y] for y in (2024,2026,2025)] for z in H_]); hot=(d.y!=2025)&(d.ev0>=95)&d.la0.between(20,40); print('%-18s homers of 100 fair, less MLB: 2024 %+.2f, 2026 %+.2f, 2025 %+.2f (one deal\'s spread %.2f) | of 100 hard flies by side'%(nm,*r.mean(0),r.std(0,ddof=1).max()),T([X[hot&(d.p>=a)&(d.p<b)].mean() for a,b in zip(DB,DB[1:])],'%+5.1f'),flush=True)
