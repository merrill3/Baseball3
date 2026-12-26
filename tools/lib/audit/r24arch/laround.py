# How much of our launch curve's gap is Savant's whole degrees? (state.md 520i)   python3 -I laround.py SEASONDIR,DIR..
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=['launch_angle','inplay','bunt','pitch_type'],low_memory=False); d['y']=p.split('pitches-')[1][:4] if 'pitches-20' in p else 'us'
    for c in ('launch_angle','inplay','bunt'): d[c]=pd.to_numeric(d[c],errors='coerce')
    d['pitch_type']=d.pitch_type.replace({'KC':'CU','CS':'CU'}); return d[(d.inplay==1)&(d.bunt!=1)&d.launch_angle.notna()]
if __name__=='__main__':
    with Pool(4) as P: M=pd.concat(P.map(one,glob.glob('/root/b3-audit/ruled/pitches-202[456]-*'))); O=pd.concat(P.map(one,[f for v in sys.argv[1].split(',') for f in glob.glob(v+'/pitches*')]))
    print('whole degrees: MLB %.3f, ours %.3f | balls'%((M.launch_angle%1==0).mean(),(O.launch_angle%1==0).mean()),len(M),len(O)); E=np.arange(-70,81,10.)
    for shift,n in ((0,'as whole.py cuts'),(.5,'cut on half degrees')):
        e=E-shift; h=lambda v:np.histogram(np.clip(v,e[0]+1e-6,e[-1]-1e-6),e)[0]/len(v)*100
        for t in ('all','FF','CH','SL','CU'):
            m,o=(M,O) if t=='all' else (M[M.pitch_type==t],O[O.pitch_type==t]); a,b=h(m.launch_angle),h(o.launch_angle); y=max(abs(h(m[m.y==k].launch_angle)-h(m[m.y!=k].launch_angle)).sum()/2 for k in ('2024','2025','2026')); print('%-20s %-4s wrong %.1f  MLB %.1f'%(n,t,abs(a-b).sum()/2,y),'| ours less MLB from -70 by 10:',' '.join('%+.1f'%x for x in b-a) if t=='all' else '')
