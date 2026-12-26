# homeedge.py's MLB table alone (r24arch's readers want it).   he.py OUT.pkl
import sys,os,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24arch'); from homeedge import *
if __name__=='__main__':
    with Pool(4) as P: M=pd.concat(P.map(one,[p for y in (2024,2025,2026) for p in sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y))])).reset_index(drop=True); M.to_pickle(sys.argv[1]); print(len(M))
