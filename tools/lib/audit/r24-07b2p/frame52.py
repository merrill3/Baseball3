# 7b2p (552): 547d's frame.py for a set of played seasons, Montreal's home games out (gates52.py, kinds52.py and told52.py read these).   python3 -W ignore frame52.py NAME ARM SEED ..   (seasons /root/w/r8/ARM-SEED; writes /root/w/v/f-NAME.pkl)
import sys,os,glob,pandas as pd; from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07d'); import frame
frame.C=frame.C+['home_team','inplay','foul','on_1b','on_2b','on_3b','outs_when_up']
def one(s): d=frame.one('/root/w/r8/%s-%s/pitches-*.tsv.gz'%(sys.argv[2],s),int(s)); n=d.game_pk.nunique(); d=d[d.home_team!='MTL'].drop(columns='home_team'); return d,n-d.game_pk.nunique()
if __name__=='__main__':
    with Pool(4) as P: R=P.map(one,sys.argv[3:])
    d=pd.concat([r[0] for r in R],ignore_index=True); d.to_pickle('/root/w/v/f-%s.pkl'%sys.argv[1]); print(sys.argv[1],len(d),'pitches; Montreal home games left out:',[r[1] for r in R])
