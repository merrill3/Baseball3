# 7b2r8: on the COPY only (after copy75.sh and build98.py): tells the recorder when a ball gets by an infielder's glove (hot's 2). No draw, no play moved.   python3 -I past614.py COPY
import sys; p=sys.argv[1]+'/js/core/ball.js'; s=open(p).read()
for a in ('hot(g, path, best.k, best.fd)','hot(g, path, stop.k, stop.fd)'): assert s.count(a)==1; s=s.replace(a,'(B3.hot614 || ((x) => x))(%s, %s.fd.pos)'%(a,a.split('path, ')[1].split('.')[0]))
open(p,'w').write(s)
