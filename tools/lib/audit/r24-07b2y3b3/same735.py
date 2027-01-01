# 7b2y3b3 (735): the three recorders' plays of an arm and a season are the same games: games and balls in play of each.   SEEDS=".." python3 -I same735.py ARM ..
import os,sys,glob,pandas as pd
def n(d,a,s):
    q=pd.concat([pd.read_csv(f,sep='\t',usecols=['game_pk','inplay','foul']) for f in sorted(glob.glob('/root/w/%s/%s-%s/pitches-*.tsv.gz'%(d,a,s)))]); return q.game_pk.nunique(),len(q),int((q.inplay.astype(bool)&~q.foul.astype(bool)).sum())
bad=0
for a in sys.argv[1:]:
    for s in os.environ['SEEDS'].split(): r=[n(d,a,s) for d in ('r733','s31','r727')]; bad+=len(set(r))>1; print(a,s,'games, pitches, balls in play',*(r[:1] if len(set(r))==1 else r),'the same in all three' if len(set(r))==1 else 'DIFFER')
print('seasons that differ:',bad)
