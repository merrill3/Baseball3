# 758 part 0: 757's counts out of the reader, and two judged rows by 757's own hold and steps (after ../r24-07b2g13/rows757.py has run).   python3 -I -B -W ignore proof758.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib758 import *
p=np.load(W+'/p757.npy')[0][list(L7.names() and ['all','2024','2025','2026','even','odd','input','judged']).index('judged')]; i=[j for j,r in enumerate(L7.names()) if r in (('A','fair','+4'),('D','speed 50th','+0'))]
print("757's hold and steps, judged: fair at +4 (52.81) %.2f | D median at 0 (81.9) %.1f"%tuple(p[i]))
