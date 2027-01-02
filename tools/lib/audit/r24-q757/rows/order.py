# is the order of games inside a file the same in two separate fetches of the same ten days (bip, foul, miss files)? counts only
import glob,os,numpy as np,pandas as pd
W='/root/w'; same=[0,0]; tot=0; contig=0; nfile=0
for f in sorted(glob.glob(W+'/bip/bip-*.csv')):
    tag=os.path.basename(f)[4:]; o={}
    for k in ('bip','foul','miss'):
        p='%s/%s/%s-%s'%(W,k,k,tag)
        if not os.path.exists(p): continue
        g=pd.read_csv(p,usecols=['game_pk'],encoding='utf-8-sig').game_pk.values; u=pd.unique(g); o[k]=u
        nfile+=1; contig+=int((np.diff(g)!=0).sum()+1==len(u))   # each game's rows in one block
    if len(o)<3: continue
    tot+=1
    for j,k in enumerate(('foul','miss')):
        a=o['bip']; b=o[k]; c=np.intersect1d(a,b); a=a[np.isin(a,c)]; b=b[np.isin(b,c)]; same[j]+=int(np.array_equal(a,b))
print('ten-day ranges with all three files',tot,'| the games come in the same order in bip and foul files:',same[0],'| bip and miss:',same[1],'| files where every game is one block of rows:',contig,'of',nfile)
