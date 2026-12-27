# 7b2f (543): the score of tossed arms.   python3 -W ignore look.py NAME .. [YEARS=2026]
from lib43 import *
Y=next((tuple(map(int,a[6:].split(','))) for a in sys.argv if a[:6]=='YEARS='),(2024,2025)); m,A=real(Y),sav(Y); print('steps from',s4(D[:-1]),'| feet from the spot',s4(F[:-1]+2.5))
for n in sys.argv[1:]:
    if n[:6]!='YEARS=': score(n,toss(n,Y),m,A)
