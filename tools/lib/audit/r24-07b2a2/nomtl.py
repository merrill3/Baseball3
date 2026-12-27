# 7b2a2: played seasons without Montreal's park (the brief keeps it out of every test): copies /root/w/r2/ARM-SEED to /root/w/r2/ARMx-SEED.   python3 nomtl.py "SEEDS" ARM ..
import sys,glob,os,shutil,pandas as pd
from multiprocessing import Pool
def one(k):
    d=pd.read_csv(k[0],sep='\t',dtype=str,keep_default_na=False); n=d.game_pk.nunique(); d=d[d.home_team!='MTL']; d.to_csv(k[1],sep='\t',index=False,compression={'method':'gzip','compresslevel':1}); return n-d.game_pk.nunique()
J=[]
for a in sys.argv[2:]:
    for s in sys.argv[1].split():
        i,o=('/root/w/r2/%s-%s'%(x,s) for x in (a,a+'x')); os.makedirs(o,exist_ok=True)
        for f in glob.glob(i+'/*'):
            if 'pitches-' in f: J.append((f,o+'/'+os.path.basename(f)))
            else: shutil.copy(f,o)
if __name__=='__main__':
    with Pool(3) as p: print('games left out:',sum(p.map(one,J,chunksize=1)),'of',len(J),'files')
