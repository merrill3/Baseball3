# The four conditions of the check, as plan.md reads them, from the judge's and the chance's print.   python3 four.py JUDGE.txt CHANCE.txt     exit 1 if any fails
import sys, re
j = open(sys.argv[1]).read(); c = open(sys.argv[2]).read()
def line(i): m = re.search(r'^%s \| ([-\d.]+) \| head ([-\d.]+)' % re.escape(i), j, re.M); return float(m[1]), float(m[2])
miss = re.search(r'MISSED: (.*)', j)[1]; k = line('k together'); l = line('k looking'); t = float(re.search(r'judge of 24: every line ([\d.]+)', c)[1])
R = [('no line missed', miss, miss == 'none'), ('strikeouts 21.95 or more', '%.3f (today %.3f)' % k, k[0] >= 21.95), ('looking at most 0.08 under today', '%+.3f (%.3f, today %.3f)' % (l[0] - l[1], *l), l[1] - l[0] <= .08), ('the tool 75 % or more', '%.1f %%' % t, t >= 75)]
for n, v, ok in R: print('%-34s %-34s %s' % (n, v, 'holds' if ok else 'FAILS'))
sys.exit(not all(r[2] for r in R))
