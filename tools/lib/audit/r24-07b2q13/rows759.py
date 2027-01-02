# 7b2q13: the ground ball's 75 rows and the steal's 30, the candidate (plan759) against joined4 and joined4n: 753's reader (736's text) with these arms. Two of the 75 (the first baseman's and the pitcher's wild throws) are read as they stand, not by own throws: 741's packed rows were not made.   SEEDS="631 632 633 634" X=plan759 D=/root/w/r727 python3 -W ignore rows759.py gb|st
import os; g=os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2y3c/rows736.py'; s=open(g).read()
s=s.replace('joined2n','joined4n').replace("'joined2'","'joined4'"); e="count('%s against joinedn'%Y,X[Y],X['joined4n'],names,m,0)"; assert s.count(e)==1
s=s.replace(e,e.replace(',0)',',1)')); __file__=g; exec(compile(s,g,'exec'))
