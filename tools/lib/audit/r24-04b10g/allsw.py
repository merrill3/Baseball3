# Every MLB swing, tracked or not (untracked ones are misses more often): type, strikes, place, miss.   allsw.py OUT.pkl
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-04b10d'); from swings import *
if __name__=='__main__': D=load('/root/b3-audit/ruled')[['t','s','z','in_','g','c','miss','same']]; D['miss']=D.miss.astype(float); D.to_pickle(sys.argv[1]); print(len(D))
