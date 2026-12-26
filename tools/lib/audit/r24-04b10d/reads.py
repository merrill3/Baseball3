# Read, not judged: wOBA a ball put in play or struck out on curves and changeups, strikeouts and wOBA by times through the order, hitters' and pitchers' strikeout spread, and what Contact, Velocity bring (a season's hitters and pitchers by rating: runs per 600 batters a sd).   reads.py RULED NAME=DIR,.. ..
import sys,json; import pandas as pd,numpy as np,glob,os; from multiprocessing import Pool
W={'walk':.69,'hit_by_pitch':.72,'single':.88,'double':1.25,'triple':1.58,'home_run':2.03}
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=['game_pk','batter','pitcher','pitch_type','events','n_thruorder_pitcher','release_speed'],low_memory=False); d['ev']=d.events.fillna('').str.strip(); f=d[d.pitch_type=='FF'].groupby('pitcher').release_speed.agg(['sum','size']); d=d[~d.ev.isin(['','truncated_pa','intent_walk'])&~d.ev.str.contains('caught_stealing|pickoff|stolen|wild')]; d['src']=os.path.dirname(p)+os.path.basename(p)[8:12]; d['w']=d.ev.map(W).fillna(0.); d['k']=d.ev.str.startswith('strikeout')*1.; f['src']=os.path.dirname(p)+os.path.basename(p)[8:12]; return d,f.reset_index()
def sd(g,m): q=g[g.n>=m]; return 100*max(0,q.k.var()-(q.k*(1-q.k)/q.n).mean())**.5
if __name__=='__main__':
    for a in sys.argv[1:]:
        n,x=a.split('=') if '=' in a else ('MLB',a)
        with Pool(4) as P: r=P.map(one,[f for q in x.split(',') for f in sorted(glob.glob(q+'/pitches-*.gz'))])
        d=pd.concat(v[0] for v in r); f=pd.concat(v[1] for v in r).groupby(['src','pitcher'])[['sum','size']].sum(); f=(f['sum']/f['size'])[f['size']>=100]; t=d.pitch_type.replace({'KC':'CU'}); th=d.n_thruorder_pitcher.clip(upper=3)
        print(n,'| wOBA by the last pitch:',' '.join('%s %.3f'%(k,d.w[t==k].mean()) for k in 'FF SI SL ST CU CH FS'.split()),'| strikeouts by time through the order',' '.join('%.1f'%(100*d.k[th==i].mean()) for i in (1,2,3)),'wOBA',' '.join('%.3f'%d.w[th==i].mean() for i in (1,2,3)))
        G=lambda w:d.groupby(['src',w]).agg(n=('k','size'),k=('k','mean'),w=('w','mean')); h,p=G('batter'),G('pitcher'); p=p.join(f.rename('v')).dropna(); p=p[p.n>=150]; c=np.cov(p.v,p.k,aweights=p.n); c2=np.cov(p.v,p.w,aweights=p.n); print('    strikeouts true sd: hitters %.2f, pitchers %.2f | a mph of the fastball between pitchers: strikeouts %+.2f points, wOBA %+.4f'%(sd(h,300),sd(p,150),100*c[0,1]/c[0,0],c2[0,1]/c2[0,0]))
        if '=' in a:
            for q in x.split(',')[:1]: pj=q+'/players-2027.json'
            R=[]
            for q in x.split(','):
                P=json.load(open(q+'/players-2027.json'))['players']; s=h[[i[0].startswith(q) for i in h.index]]
                for (_,b),v in s.iterrows():
                    y=P.get('p%d'%b) or P.get(str(b)); z=(y or {}).get('ratings') or {}
                    if v.n>=200 and 'contact' in z: R.append((z['contact'],v.n,v.k,v.w,z.get('power',z.get('rawPower',np.nan)),z.get('discipline',np.nan)))
            if R: R=np.array(R,float); w=R[:,1]; c=np.cov(R[:,0],R[:,2],aweights=w); c2=np.cov(R[:,0],R[:,3],aweights=w); s=c[0,0]**.5; print('    Contact (sd %.1f): strikeouts %+.2f points a sd, runs per 600 %+.1f'%(s,100*c[0,1]/s,600*c2[0,1]/s/1.2))
