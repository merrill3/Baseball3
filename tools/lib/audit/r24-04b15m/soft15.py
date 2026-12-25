# Soft contact in every arm: fair balls under 60 mph, and low ones under 75 (codes are results, 0 to 11).   SCR=.. python3 soft15.py   (reads every .bip in SCR/pit)
import sys,glob,re; sys.path.insert(0,__import__('os').environ['T'])
from lib15 import *
K=np.array('FF SI FC SL ST CU CH FS'.split()+['x']*9)
arms=sorted({re.sub(r'-\d+\.bip','',f.split('/')[-1]) for f in glob.glob(S+'/pit/*.bip')})
for a in arms:
    fs=sorted(glob.glob(f'{S}/pit/{a}-*.bip'))[:4]; q=np.concatenate([np.fromfile(f,'<f4').reshape(-1,17) for f in fs]); k=q[:,5].astype(int)
    print('%-5s'%a,fs[0][-7:-4],'5th by code',{t:round(float(np.percentile(q[k==t,0],5)),1) for t in range(12) if (k==t).sum()>500},'<60 %.2f'%(100*(q[:,0]<60).mean()),'low, under 75 %.2f'%(100*((q[:,0]<75)&(q[:,1]<10)).mean()),'pop-ups <60 %.2f'%(100*((q[:,0]<60)&(q[:,1]>50)).mean()))
