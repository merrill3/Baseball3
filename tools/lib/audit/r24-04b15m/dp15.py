# Double plays, homers by type and balls in play from the MLB-column seasons.   python3 -I dp15.py NAME=DIR,DIR ..
import pandas as pd,sys,glob; from multiprocessing import Pool
U=['game_pk','events','description','pitch_type','launch_angle','launch_speed','on_1b','outs_when_up']
def rd(f): d=pd.read_csv(f,sep='\t',usecols=lambda c:c in U,low_memory=False); d['game_pk']=f.split('/')[-2]+f[-14:-10]+d.game_pk.astype(str); return d[d.events.notna()&(d.events!='')]
if __name__=='__main__':
    A=[('MLB 24-26',[f for y in (2024,2025,2026) for f in glob.glob(f'/root/b3-audit/ruled/pitches-{y}-*.tsv.gz')])]+[(a.split('=')[0],[f for x in a.split('=')[1].split(',') for f in glob.glob(x+'/pitches-*.tsv.gz')]) for a in sys.argv[1:]]
    with Pool(3) as P:
        for n,F in A:
            d=pd.concat(P.map(rd,F)); g=d.game_pk.nunique()*2; dp=d.events.isin(['grounded_into_double_play','double_play','grounded_into_triple_play']); la=pd.to_numeric(d.launch_angle,errors='coerce'); k=(pd.to_numeric(d.on_1b,errors='coerce').notna())&(d.outs_when_up<2); b=k&(la<10)
            print('%-10s double plays a team-game %.3f | of grounders with first taken, under 2 out: %.1f %% (%.2f such balls a team-game)'%(n,dp.sum()/g,100*dp[b].mean(),b.sum()/g))
