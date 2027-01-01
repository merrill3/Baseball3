# 7b2pt2 (727), (a): the ground ball's 75 rows, joined beside t16f, with the null pairs.   python3 -W ignore gb727.py      table: out/gb-rows.txt
import sys; from lib727 import *; sys.argv=['x']; proof('/root/w/s31',ARMS); sys.path.insert(0,M7+'r24-07b2f50'); import lib50
from multiprocessing import Pool
if __name__=='__main__':
    M=lib50.T50('MLB'); lib50.T50('t16f')
    with Pool(3) as p: T=dict(zip(ARMS,p.map(lib50.T50,ARMS)))
    J=lib50.judged(M); assert len(M['n'])==75 and J.sum()==71
    with open(H7+'/out/gb-rows.txt','w') as f: compare(['%s %s'%k for k in zip(M['g'],M['n'])],{a:(t['lv'],t['er']) for a,t in T.items()},M['lv'],M['er'],PAIRS['gb'],f,J)
