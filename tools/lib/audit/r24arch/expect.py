# Do MLB's hitters expect? Same pitcher, pitch type, count and place: does the pitch just seen, or how usual the pitch is in this count, change swings, misses, and how early the bat gets there? (state.md 503b)  python3 -I expect.py    ruler.py's cache, 2024-26
import pandas as pd,numpy as np,glob; from multiprocessing import Pool
N='game_pk at_bat_number pitch_number pitcher batter balls strikes release_speed plate_x plate_z sz_top sz_bot swing whiff bunt launch_speed inplay intercept_ball_minus_batter_pos_y_inches bat_speed n_thruorder_pitcher'.split()
F={'FF':'fast','SI':'fast','FC':'cut','SL':'brk','ST':'brk','CU':'brk','KC':'brk','SV':'brk','CH':'off','FS':'off'}
def load(f):
    d=pd.read_csv(f,sep='\t',usecols=N+['pitch_type','stand'],low_memory=False)
    for c in N: d[c]=pd.to_numeric(d[c],errors='coerce')
    d['y']=int(f.split('pitches-')[1][:4]); return d
def eff(d,y,x,cell,ctl):   # within-cell slope of y on x, controls ctl, errors by pitcher
    t=d[[y,x,'pitcher',cell]+ctl].dropna(); g=t.groupby(cell); M=(t[[y,x]+ctl]-g[[y,x]+ctl].transform('mean')).values.astype(float); X=M[:,1:]; A=np.linalg.pinv(X.T@X); b=A@(X.T@M[:,0]); r=M[:,0]-X@b
    U=pd.DataFrame(X*r[:,None]).groupby(t.pitcher.values).sum().values; return b[0],np.sqrt((A@(U.T@U)@A)[0,0]),len(t)
if __name__=='__main__':
    with Pool(4) as P: d=pd.concat(P.map(load,[f for y in (2024,2025,2026) for f in glob.glob(f'/root/b3-audit/ruled/pitches-{y}-*.tsv.gz')]),ignore_index=True)
    d['fam']=d.pitch_type.map(F); d=d[d.fam.notna()].sort_values(['game_pk','at_bat_number','pitch_number']); g=d.groupby(['game_pk','at_bat_number'])
    ok=g.pitch_number.diff()==1; p1=g.pitch_type.shift(1).where(ok); p2=g.pitch_type.shift(2).where(ok&(g.pitch_number.diff(2)==2)); d['same1']=(p1==d.pitch_type).astype(float).where(p1.notna()); d['same2']=((p1==d.pitch_type)&(p2==d.pitch_type)).astype(float).where((p1==d.pitch_type)&p2.notna())
    d['dv']=d.release_speed-g.release_speed.shift(1).where(ok); k=['pitcher','y','stand','balls','strikes']; n=d.groupby(k).pitch_type.transform('size'); m=d.groupby(k+['pitch_type']).pitch_type.transform('size'); d['use']=((m-1)/(n-1)).where(n>=60)
    h=(d.plate_z-d.sz_bot)/(d.sz_top-d.sz_bot); d['bx']=np.clip(np.floor(d.plate_x*np.where(d.stand=='R',1,-1)/.35),-6,6); d['bz']=np.clip(np.floor(h*5),-4,8); d['loc']=d.bx*100+d.bz
    d['c1']=d.groupby(['pitcher','y','pitch_type','stand','balls','strikes']).ngroup(); d['c2']=d.groupby(['pitcher','y','pitch_type','stand']).ngroup()
    # place and count as outcomes' own averages by family, so a cell isn't split too thin
    s=(d.swing==1)&(d.bunt!=1); d['sw']=100.*d.swing.eq(1); d['mi']=(100.*d.whiff.eq(1)).where(s); d['front']=d.intercept_ball_minus_batter_pos_y_inches.where(s); d['ev']=d.launch_speed.where(d.inplay==1)
    for y in ('sw','mi','front','ev'): d['x'+y]=d[y].groupby([d.fam,d['loc'],d.balls,d.strikes]).transform('mean')
    took=(g.swing.shift(1)==0)&ok; bh=d.groupby(['batter','y','fam'])
    for y in ('sw','mi','front','ev'): n1=bh[y].transform('count'); d['b'+y]=((bh[y].transform('sum')-d[y].fillna(0))/(n1-d[y].notna())).where(n1>=40)
    print('front: inches in front of the hitter the bat meets the ball (more = earlier); each line: effect (error)')
    full=d
    for nm0,d in (('EVERY PITCH, the hitter held',full),('ONLY when the pitch before was taken (its result tells the pitcher less)',full[took])):
        print('\n=== '+nm0)
        for x,c,t in (('same1','c1','the pitch before was the same type (against another type)'),('same2','c1','two before were too (against one)'),('use','c2','the pitch is 50 points more usual for this pitcher in this count')):
            print('\n'+t); q=.5 if x=='use' else 1
            for fam in ('fast','brk','off'):
                e=d[d.fam==fam]; print('  %-5s'%fam,' | '.join('%s %+.2f (%.2f)'%(nm,*[q*v for v in eff(e,y,x,c,['x'+y,'b'+y]+(['release_speed'] if y!='sw' else []))[:2]]) for y,nm in (('sw','swings %'),('mi','misses %'),('front','front in'),('ev','exit mph'))),' n',int(e[x].notna().sum()))
