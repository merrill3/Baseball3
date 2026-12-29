# 7b2u2 part 1: the fitted cells, MLB beside ours, with and without the full count under two out.   python3 -I -W ignore cells659.py DIR ARM SEED .. > out/targets.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib659 import *
if __name__=='__main__':
    D,A=sys.argv[1:3]; S=[int(x) for x in sys.argv[3:]]; o=ours(D,A,S)
    for drop in (0,1):
        M,O=prep(mlb(),drop),prep(dict(o),drop); print('\n==== TRIES OF 100 CHANCES, %s: MLB 2024 to 2026, ours %s %s'%('every try (658\'s cells)' if not drop else 'LESS THE TRIES ON A FULL COUNT UNDER TWO OUT: THE TARGETS',A,' '.join(map(str,S))))
        show(fitted(M),fitted(O),FIT+[('second','all'),('third','all'),('second','outs of 100 tries')]); print('  tries a season left out: MLB',{b:round((len(M['Tall'][M['Tall'].base==b])-len(M['T'][M['T'].base==b]))/3,1) for b in (1,2)},'ours',{b:round((len(O['Tall'][O['Tall'].base==b])-len(O['T'][O['T'].base==b]))/len(S),1) for b in (1,2)})
