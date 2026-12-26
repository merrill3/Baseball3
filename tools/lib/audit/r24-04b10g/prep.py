# MLB's tracked swings (r24-04b10d/part1.py's first line).   prep.py RULED OUT.pkl
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-04b10d'); from swings import *
if __name__=='__main__': D=load(sys.argv[1]); D=D[(D.bs>50)&D.ad.notna()].reset_index(drop=True); D.to_pickle(sys.argv[2]); print(len(D),D.y.value_counts().to_dict())
