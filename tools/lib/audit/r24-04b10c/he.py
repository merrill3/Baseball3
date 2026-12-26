# The MLB pickle habits.py reads (homeedge.py's own columns).   python3 -I he.py CACHE OUT.pkl
import sys; sys.path.insert(0,sys.path[0] if 'r24arch' in sys.path[0] else __file__.rsplit('/',2)[0]+'/r24arch'); import pandas as pd,glob; from multiprocessing import Pool; import homeedge as H
if __name__=='__main__':
    with Pool(4) as P: pd.concat(P.map(H.one,sorted(glob.glob(sys.argv[1]+'/pitches-*')))).reset_index(drop=True).to_pickle(sys.argv[2])
