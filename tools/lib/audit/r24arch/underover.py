# Where MLB's bats pass the ball, under or over, on every swing, by height and pitch type (Savant's swing timing page; state.md 507f), beside our engine's own rule.   python3 -I underover.py DIR ARM.json     DIR: h-TYPE-YEAR-{all,2,4,9}.csv (all, in play, foul, whiff)
import pandas as pd,numpy as np,glob,sys,json; from multiprocessing import Pool; from statistics import NormalDist
N=NormalDist(); T=['FF','SI','FC','SL','ST','CU','CH','FS']; Z=['Low','Middle','High']; A=json.load(open(sys.argv[2])); M=A['SWING.meet']; NR=A['SWING.near']['by']; IVB={'FF':15.8,'SI':8,'FC':7.2,'SL':1.4,'ST':.2,'CU':-9.3,'CH':5.2,'FS':3}
def load(p):
    d=pd.read_csv(p,sep='\t',usecols=['pitch_type','swing','bunt','plate_z','sz_top','sz_bot'],low_memory=False); d['pitch_type']=d.pitch_type.replace({'KC':'CU'})
    for c in d.columns[1:] if d.columns[0]=='pitch_type' else [c for c in d.columns if c!='pitch_type']: d[c]=pd.to_numeric(d[c],errors='coerce')
    return d[(d.swing==1)&(d.bunt!=1)].dropna()
def get(t,c):
    x=pd.concat([pd.read_csv(f'{sys.argv[1]}/h-{t}-{y}-{c}.csv',encoding='utf-8-sig') for y in(2025,2026)]); return {z:(g.n_swings.sum(),*(np.average(g[k],weights=g.n_swings) for k in('over_percent','lined_up_percent','under_percent','whiff_rate'))) for z,g in x.groupby('pitchzone_height_code')}
if __name__=='__main__':
    with Pool(4) as p: d=pd.concat(p.map(load,[f for y in(2025,2026) for f in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)]))
    d['h']=(d.plate_z-d.sz_bot)/(d.sz_top-d.sz_bot); print('type | zone: feet, swings | over, lined up, under | mean and spread, inches (+ under) | ours at that height | in play over/under | foul over/under | whiff over/under'); K={}
    for t in T:
        a,i,f,w=(get(t,c) for c in('all','2','4','9')); n=sum(a[z][0] for z in Z); q=d[d.pitch_type==t].sort_values('h'); lo,hi=q.h.quantile(a['Low'][0]/n),q.h.quantile(1-a['High'][0]/n); P=[]
        for z,m in zip(Z,(q.h<=lo,(q.h>lo)&(q.h<=hi),q.h>hi)):
            ov,un=a[z][1],a[z][3]; zo,zu=N.inv_cdf(ov),N.inv_cdf(1-un); s=4/(zu-zo); mu=2-zu*s; ft=q.plate_z[m].mean(); me=-(M['at']-M['height']*(ft-2.55)-M['rise']*(IVB[t]-8)+NR['mid'][t]-NR['slope'][t]*(ft-2.55)); P.append((ft,mu,me,a[z][0]))
            print('%-2s %-6s %.2f %6d | %.3f %.3f %.3f | %+.2f %.2f | %+.2f | %.2f/%.2f | %.2f/%.2f | %.2f/%.2f'%(t,z,ft,a[z][0],ov,a[z][2],un,mu,s,me,i[z][1],i[z][3],f[z][1],f[z][3],w[z][1],w[z][3]))
        P=np.array(P); print('   zone edges %.2f %.2f | inches a foot: MLB low to middle %.2f, middle to high %.2f, all %.2f | ours %.2f'%(lo,hi,(P[1,1]-P[0,1])/(P[1,0]-P[0,0]),(P[2,1]-P[1,1])/(P[2,0]-P[1,0]),(P[2,1]-P[0,1])/(P[2,0]-P[0,0]),M['height']+NR['slope'][t]))
