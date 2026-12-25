# Are our hitters as early on each kind as MLB's? Depth of fair balls in inches (ours from the swing's time by SWING.depthMap), by type.   SCR=.. python3 depths.py COPY DIR,DIR
import sys,os,re,json,glob,subprocess,numpy as np,pandas as pd; S=os.environ['SCR']
D=json.loads(subprocess.run(['node','-e',"const B3=require(process.argv[1]+'/tools/lib/load.js').loadCore();console.log(JSON.stringify(B3.tune.SWING.depthMap))",os.path.abspath(sys.argv[1])],capture_output=True,text=True).stdout); print(D)
o=pd.concat([pd.read_csv(f,sep='\t',usecols=['pitch_type','inplay','bunt','timing','swing','plate_x','plate_z','stand'],low_memory=False) for p in sys.argv[2].split(',') for f in glob.glob(p+'/pitches-*')]); o=o[(o.inplay==1)&(o.bunt!=1)]; o['dep']=np.interp(o.timing,D['tm'],D['depth'])
m=pd.read_pickle(S+'/m/sw23.pkl'); m=m[(m.inplay==1)&m.front.notna()]; Q=[2,5,10,25,50,75,90,95,98]
print('percentiles',Q)
for t in 'FF SI FC SL ST CU CH FS'.split(): a,b=m[m.t==t].front,o[o.pitch_type.replace({'KC':'CU'})==t].dep; print(t,' '.join('%5.1f'%x for x in np.percentile(a,Q)),'| ours',' '.join('%5.1f'%x for x in np.percentile(b,Q)),'| mean %.1f %.1f sd %.1f %.1f'%(a.mean(),b.mean(),a.std(),b.std()))
