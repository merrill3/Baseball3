# Why do our hardest balls leave too low? MLB 2024 to 2026 beside ours (state.md 521b).   python3 -I hardlow.py CACHE.pkl DIR..
import pandas as pd,numpy as np,glob,sys,os; from multiprocessing import Pool
C='events pitch_type stand strikes plate_x plate_z release_speed vaa launch_speed launch_angle hc_x hc_y inplay foul bunt attack_angle attack_direction swing_path_tilt bat_speed spray'.split(); T='events pitch_type stand'.split()
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False)
    for c in d:
        if c not in T: d[c]=pd.to_numeric(d[c],errors='coerce')
    d['y']=int(os.path.basename(p)[8:12]); return d[(d.inplay==1)&(d.bunt!=1)&d.launch_angle.notna()&d.launch_speed.notna()]
if __name__=='__main__':
    c=sys.argv[1]
    with Pool(4) as P:
        if os.path.exists(c): M=pd.read_pickle(c)
        else: M=pd.concat(P.map(one,[p for y in (2024,2025,2026) for p in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)])); M.to_pickle(c)
        O=pd.concat(P.map(one,[p for x in sys.argv[2:] for p in glob.glob(x+'/pitches-*')]))
    O['launch_angle']=np.floor(O.launch_angle+.5); E=[-90,-20,-10,0,5,10,15,20,25,30,40,90]; h=lambda d:' '.join('%5.1f'%v for v in np.histogram(d.launch_angle+.01,E)[0]/len(d)*100)
    M=M.reset_index(drop=True); O=O.reset_index(drop=True)
    for D in (M,O): D['pt']=D.pitch_type.replace({'KC':'CU','CS':'CU'})
    print('launch, % in each slice from',E[:-1])
    for a,b in ((90,95),(95,100),(100,105),(105,110),(110,130)):
        for n,D in (('MLB',M),('Sim',O)): q=D[D.launch_speed.between(a,b,inclusive='left')]; print('%d-%d %s n %6d share %4.1f | %s | mean %.1f median %.1f SD %.1f'%(a,b,n,len(q),len(q)/len(D)*100,h(q),q.launch_angle.mean(),q.launch_angle.median(),q.launch_angle.std()))
    print('105+ within a bat speed, pitch type, height: median launch and % at -90..5, 5..25 | MLB, Sim')
    for lab,col,cuts in (('bat','bat_speed',(60,68,71,74,77,80,95)),('height','plate_z',(0,1.8,2.2,2.6,3,5)),('pitch mph','release_speed',(70,82,87,92,96,104))):
        for a,b in zip(cuts,cuts[1:]):
            r=[]
            for D in (M,O): q=D[(D.launch_speed>=105)&D[col].between(a,b,inclusive='left')]; r.append('n %5d med %5.1f  low %4.1f mid %4.1f'%(len(q),q.launch_angle.median(),(q.launch_angle<5).mean()*100,q.launch_angle.between(5,24).mean()*100))
            print('  %-9s %5.1f-%5.1f | '%(lab,a,b)+' | '.join(r))
    for t in ('FF','SI','FC','SL','ST','CU','CH'):
        r=[]
        for D in (M,O): q=D[(D.launch_speed>=105)&(D.pt==t)]; r.append('n %5d med %5.1f  low %4.1f mid %4.1f'%(len(q),q.launch_angle.median(),(q.launch_angle<5).mean()*100,q.launch_angle.between(5,24).mean()*100))
        print('  %-21s | '%t+' | '.join(r))
    # exit speed by launch at one bat speed and one pitch speed: where is the peak?
    print('exit speed by launch, bat 71-75, pitch 90-96 mph: median and 90th percentile'); L=[-30,-20,-10,-5,0,5,10,15,20,25,30,35,40,50]
    for n,D in (('MLB',M),('Sim',O)):
        q=D[D.bat_speed.between(71,75)&D.release_speed.between(90,96)]; g=q.groupby(pd.cut(q.launch_angle+.01,L)).launch_speed; print(' ',n,'med',' '.join('%5.1f'%v for v in g.median()),'| 90th',' '.join('%5.1f'%v for v in g.quantile(.9)))
    # MLB only: exit speed by launch less the bat's angle: the head-on point
    q=M[M.bat_speed.between(71,75)&M.release_speed.between(90,96)&M.attack_angle.notna()].copy(); q['r']=q.launch_angle-q.attack_angle; R=[-40,-30,-20,-10,-5,0,5,10,15,20,30,40]
    for a,b in ((-5,5),(5,10),(10,15),(15,25)): g=q[q.attack_angle.between(a,b)].groupby(pd.cut(q.r,R)).launch_speed; print('  attack %d..%d exit by launch-attack from'%(a,b),R[:-1],' '.join('%5.1f'%v for v in g.median()),'| 90th',' '.join('%5.1f'%v for v in g.quantile(.9)))
    print('attack angle by exit speed:',M.groupby(pd.cut(M.launch_speed,[0,60,80,90,95,100,105,110,130])).attack_angle.agg(['mean','std']).round(1).T.to_string())
