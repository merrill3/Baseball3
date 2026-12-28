# 547d checked: each pitcher's step under his own fastball (four-seam; mph), by kind: 10 25 50 75 90 over pitchers with 100 of each. MLB 2024-26 against ours (l1 on 104, 105). Run with python3 -I, scratchpad as the argument.
import glob,pandas as pd,numpy as np,sys
c=['game_date','pitch_type','release_speed','pitcher']
def load(g,yr=None):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda x:x in c,low_memory=False) for f in sorted(glob.glob(g))]).reset_index(drop=True)
    d['yr']=yr if yr else pd.to_datetime(d.game_date).dt.year; d['release_speed']=pd.to_numeric(d.release_speed,errors='coerce'); return d
m=load('/root/b3-audit/ruled/pitches-202[456]-*.tsv.gz'); o=pd.concat([load(sys.argv[1]+'/ec/d7l-%d/pitches-*.tsv.gz'%s,s) for s in (104,105)])
for n,d in (('MLB ',m),('ours',o)):
    g=d.groupby(['pitcher','yr','pitch_type']).release_speed.agg(['mean','size']).reset_index(); g=g[g['size']>=100]
    ff=g[g.pitch_type=='FF'].set_index(['pitcher','yr'])['mean']
    print(n,'pitchers with 100 four-seamers: %d; their average, 10 25 50 75 90:'%len(ff),' '.join('%.1f'%v for v in np.percentile(ff,[10,25,50,75,90])))
    for k in ['SI','FC','SL','ST','CU','CH','FS']:
        x=g[g.pitch_type==k].set_index(['pitcher','yr'])['mean']; st=(x-ff).dropna()
        if len(st)>=20: print('  %s step:'%k,' '.join('%+.1f'%v for v in np.percentile(st,[10,25,50,75,90])),'| sd %.2f | n %d'%(st.std(),len(st)))
