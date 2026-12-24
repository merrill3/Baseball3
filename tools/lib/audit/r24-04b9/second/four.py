# The four conditions of the check, as plan.md reads them, from the judge's and the chance's print.   python3 four.py JUDGE.txt CHANCE.txt HEAD BUILD SEEDS     from the repo's root; exit 1 if any fails. Strikeouts unrounded (exact.py): the judge prints two decimals
import sys, re, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from exact import ex
j = open(sys.argv[1]).read(); c = open(sys.argv[2]).read()
miss = re.search(r'MISSED: (.*)', j)[1]; X = ex(*sys.argv[3:6]); k, l = X['k together'], X['k looking']; t = float(re.search(r'judge of 24: every line ([\d.]+)', c)[1])
R = [('no line missed', miss, miss == 'none'), ('strikeouts 21.95 or more', '%.4f (today %.4f)' % k, k[0] >= 21.95), ('looking at most 0.08 under today', '%+.4f (%.4f, today %.4f)' % (l[0] - l[1], *l), l[1] - l[0] <= .08), ('the tool 75 % or more', '%.1f %%' % t, t >= 75)]
for n, v, ok in R: print('%-34s %-34s %s' % (n, v, 'holds' if ok else 'FAILS'))
sys.exit(not all(r[2] for r in R))
