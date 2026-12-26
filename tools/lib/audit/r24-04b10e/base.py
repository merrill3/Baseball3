# The brief's table for MLB and played seasons: own middle, scatter, own height, balls by place by level of use; ties between counts.   python3 -I base.py NAME=DIR,DIR ..   (MLB always first)
from importlib import util; import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib10e import *
if __name__=='__main__':
    M=mlb(); b=balls(M); S=[('MLB',M)]+[(a.split('=')[0],played(a.split('=')[1]) if not a.endswith('.f32') else again(a.split('=')[1])) for a in sys.argv[1:]]
    for n,D in S: D=val(D,b); table(n,D); ties(n,D)
