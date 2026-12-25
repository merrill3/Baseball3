# The home side's edge, ours beside MLB's: games won, runs, and what it is made of (state.md 501d).  python3 -I home.py SEASONDIR ..   MLB: cache v1, 2021-26, regular season as cached
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
def one(a):
    n,fs=a; d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda c:c in 'game_pk inning_topbot bat_score post_bat_score events swing whiff description balls strikes plate_x plate_z sz_top sz_bot launch_speed release_speed pitch_type'.split(),low_memory=False) for f in fs],ignore_index=True)
    for c in 'swing whiff plate_x launch_speed release_speed plate_z sz_top sz_bot'.split(): d[c]=pd.to_numeric(d[c],errors='coerce')
    d['h']=d.inning_topbot.eq('Bot'); o={}
    e=d.events.fillna('').astype(str); p=d[(e!='')&~e.isin(['nan','truncated_pa','caught_stealing_2b'])]; v=p.events.astype(str); D=lambda x,g:100*(x[g].mean()-x[~g].mean())
    o['strikeouts, points']=D(v.str.startswith('strikeout').astype(float),p.h); o['walks, points']=D(v.isin(['walk']).astype(float),p.h); o['homers, points']=D(v.eq('home_run').astype(float),p.h); b=p[p.launch_speed.notna()&~v.str.startswith('strikeout')]; o['hits on balls in play, points']=D(b.events.isin(['single','double','triple']).astype(float),b.h); o['exit speed, mph']=D(b.launch_speed,b.h)/100
    w=d[d.swing==1]; o['misses, points']=D((w.whiff==1).astype(float),w.h); f=d[d.pitch_type=='FF']; o['four-seamers faced, mph']=D(f.release_speed,f.h)/100
    t=d[d.description.isin(['called_strike','ball'])]; ed=((t.plate_x.abs()-.83).abs()<.25)&t.plate_z.between(t.sz_bot,t.sz_top); t=t[ed]; o['called strikes at the edges, points']=D(t.description.eq('called_strike').astype(float),t.h); return n,o
if __name__=='__main__':
    J=[(str(y),glob.glob(f'/root/b3-audit/cache/pitches-{y}-*.tsv.gz')) for y in range(2021,2027) if glob.glob(f"/root/b3-audit/cache/pitches-{y}-*.tsv.gz")]+[(x[-3:],glob.glob(x+'/pitches-*.tsv.gz')) for x in sys.argv[1:]]
    with Pool(4) as P: R=P.map(one,J,1)
    print('%-38s'%'home side less visitors'+''.join('%8s'%n for n,_ in R)+'     MLB    ours'); [print('%-38s'%k+''.join('%8.2f'%o[k] for _,o in R)+'%8.2f%8.2f'%(np.mean([o[k] for n,o in R if len(n)==4]),np.mean([o[k] for n,o in R if len(n)==3]))) for k in R[0][1]]
