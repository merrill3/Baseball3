# 7b2g1b: does the bench give what the season gives? The base's own timing on MLB's swings.   python3 -W ignore bench0.py
from benchlib import *
d=swings(160000); write(d); x=run({},'b0'); e=told(d,x); score(d,e,'the base')
