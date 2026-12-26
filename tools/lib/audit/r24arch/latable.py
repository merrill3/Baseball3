# The launch curve taken apart for an outside question: by type, height, strikes, speed, hitter, bat angle (state.md 520k).   python3 -I latable.py DIR..
import pandas as pd,numpy as np,glob,sys,os; from multiprocessing import Pool
C='batter pitch_type plate_x plate_z launch_speed launch_angle inplay foul bunt strikes stand attack_angle bat_speed release_speed vaa miss_distance intercept_ball_minus_batter_pos_y_inches timing swing whiff'.split(); T=['FF','SI','FC','SL','ST','CU','CH','FS']
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False)
    for c in C:
        if c in d and c not in('pitch_type','stand'): d[c]=pd.to_numeric(d[c],errors='coerce').astype('float32')
    d['t']=d.pitch_type.replace({'KC':'CU','CS':'CU'}); b=os.path.basename(p)[8:12]; d['y']=b if 'ruled' in p else p.split('/')[-2][-3:]; d['n']=1; return d[(d.swing==1)&(d.bunt!=1)]
if __name__=='__main__':
    with Pool(4) as P: M=pd.concat(P.map(one,[p for y in (2024,2025,2026) for p in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)])); O=pd.concat(P.map(one,[p for x in sys.argv[1:] for p in glob.glob(x+'/pitches-*')]))
    print('ours filled:',{c:round(O[O.inplay==1][c].notna().mean(),2) for c in C if c in O}); O['launch_angle']=np.floor(O.launch_angle+.5); E=[-91,-60,-50,-40,-30,-20,-10,0,10,20,30,40,50,60,91]; h=lambda v:np.histogram(v,np.array(E)-.5)[0]/max(len(v),1)*100; f=lambda v:' '.join('%4.1f'%x for x in v); m,o=[D[(D.inplay==1)&D.launch_angle.notna()] for D in (M,O)]; print('slices from',E[:-1]); w=lambda a,b:abs(h(a)-h(b)).sum()/2
    def row(n,a,b): a,b=a.launch_angle,b.launch_angle; print('%-14s MLB %s | mean %.1f sd %.1f n %d'%(n,f(h(a)),a.mean(),a.std(),len(a))); print('%-14s us  %s | mean %.1f sd %.1f wrong %.1f'%('',f(h(b)),b.mean(),b.std(),w(a,b)))
    row('all',m,o); q=[.01,.05,.1,.25,.5,.75,.9,.95,.99]; print(q,m.launch_angle.quantile(q).tolist(),o.launch_angle.quantile(q).tolist(),'skew %.2f %.2f kurt %.2f %.2f'%(m.launch_angle.skew(),o.launch_angle.skew(),m.launch_angle.kurt(),o.launch_angle.kurt()))
    for t in T: row(t,m[m.t==t],o[o.t==t])
    for lo,hi in ((0,1.5),(1.5,2.2),(2.2,2.8),(2.8,3.4),(3.4,6)): row('height %.1f-%.1f'%(lo,hi),*[D[D.plate_z.between(lo,hi)] for D in (m,o)])
    for lo,hi in ((0,60),(60,75),(75,85),(85,95),(95,105),(105,125)): row('mph %d-%d'%(lo,hi),*[D[D.launch_speed.between(lo,hi,inclusive='left')] for D in (m,o)])
    for k in (0,1,2): row('strikes %d'%k,m[m.strikes==k],o[o.strikes==k])
    for n,D in (('MLB',m),('us',o)): g=D.groupby(['y','batter']).launch_angle.agg(['mean','std','size']); g=g[g['size']>=150]; print(n,'hitters: true sd of mean %.2f, within sd %.1f, true sd of within %.2f'%(np.sqrt(max(0,g['mean'].var()-(g['std']**2/g['size']).mean())),np.sqrt((g['std']**2).mean()),np.sqrt(max(0,g['std'].var()-(g['std']**2/2/g['size']).mean()))))
    a=m[m.attack_angle.between(-40,60)]; r=a.launch_angle-a.attack_angle; print('MLB launch less attack angle: mean %.1f sd %.1f skew %.2f'%(r.mean(),r.std(),r.skew()),f(h(r)),'corr %.2f'%a.launch_angle.corr(a.attack_angle)); a=a.assign(d=a.intercept_ball_minus_batter_pos_y_inches,k=pd.cut(a.attack_angle,[-40,-5,0,5,10,15,20,25,60])); print(a.groupby('k',observed=True).launch_angle.agg(['size','mean','median','std',lambda x:100*(x>40).mean(),lambda x:100*(x<-20).mean()]).round(1).to_string())
    a['e']=pd.cut(a.d,[0,18,22,26,30,34,38,42,46,60]); print(a.groupby('e',observed=True).agg(n=('n','size'),la=('launch_angle','median'),sd=('launch_angle','std'),up=('launch_angle',lambda x:100*(x>40).mean()),dn=('launch_angle',lambda x:100*(x<-20).mean()),aa=('attack_angle','mean')).round(1).to_string())
    for n,D in (('MLB',M),('us',O)): s=D[D.launch_angle.notna()]; print(n,'fouls of swings %.3f, fouls with an angle %.2f'%(D.foul.mean(),D[D.foul==1].launch_angle.notna().mean()),'all contact',f(h(s.launch_angle)),'| fair share by slice',[round((s[s.launch_angle.between(a-.5,b-.5)].inplay==1).mean(),2) for a,b in zip(E[:-1],E[1:])])
