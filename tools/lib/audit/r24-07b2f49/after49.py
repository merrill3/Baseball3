# 7b2f49 (718): runs in the half-inning after the batter reached on an error (read only; MLB's files here hold no scores).   python3 -I -W ignore after49.py ARM ..
import sys,glob,pandas as pd
for a in sys.argv[1:]:
    R=[]
    for s in (631,632,633,634):
        d=pd.concat([pd.read_csv(f,sep='\t',usecols='game_pk at_bat_number pitch_number inning inning_topbot events bat_score post_bat_score'.split()) for f in glob.glob('/root/w/s31/%s-%d/pitches-*.tsv.gz'%(a,s))]); d=d.sort_values(['game_pk','at_bat_number','pitch_number']); k=['game_pk','inning','inning_topbot']
        e=d[d.events=='field_error'].drop_duplicates(k).set_index(k).post_bat_score; end=d.groupby(k).post_bat_score.max(); r=(end.reindex(e.index)-e); R.append((r.sum(),len(r),d.game_pk.nunique()))
    print('%s: runs later in the half-inning, each half-inning with an error %.3f; a team-game %.3f; seasons %s'%(a,sum(x[0] for x in R)/sum(x[1] for x in R),sum(x[0] for x in R)/2/sum(x[2] for x in R),' '.join('%.3f'%(x[0]/x[1]) for x in R)))
