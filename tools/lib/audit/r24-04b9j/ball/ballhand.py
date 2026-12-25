# The ball moved by hand, read by ballfit's arithmetic on an arm's own balls.   SCR=.. THIN=8 python3 ballhand.py ARM:SEEDS BASE.json OUT.json|- NUMBER=+x .. [/ NUMBER=+x ..]     (numbers as ballfit names them; '/' starts another try; OUT is the last)
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); from ballfit import *; a, b, o = sys.argv[1:4]; L = json.load(open(b)); d, i = load(a, float(E_('THIN', 8))); p0 = read(L); F = Fit(d, i, p0); tell('as played', F.out(p0)[0])
for q in ' '.join(sys.argv[4:]).split('/'):
    p = dict(p0)
    for z in q.split(): k, v = z.split('='); p[k] += float(v)
    print(); tell(q.strip()[:60], F.out(p)[0])
if o != '-': json.dump(write(p, L), open(o, 'w'), indent=1)
