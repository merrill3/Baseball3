#!/bin/sh
# 7b2f13 (667): builds the scratch copy: today's js/, the old tries' levers (r24-07b2f7/scratch-ball.patch: BALL.way, BALL.quick's edge and by), the recorders' marks (past.sh, copy.sh, copy12.sh), "got by" told under quick.edge too, and BALL.spot.by: the infielders' scatter by state and batter's side,
# [deep, across] ft, or [[share, deep off, across off, sd deep], [.. the other], sd across] for two depths, the depth's one draw picking the place. Lever left out: the game as it was. Adds no draw.   sh copy13.sh /root/w/c651
case "$(realpath $1)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
D=$1; H=$(cd "$(dirname "$0")/.." && pwd); G=$(git -C $H rev-parse --show-toplevel); rm -rf $D; mkdir -p $D; git -C $G archive HEAD js tools index.html | tar x -C $D; (cd $D && patch -s -p0 < $H/r24-07b2f7/scratch-ball.patch) || exit 1
sh $H/r24-07b2f10/past.sh $D; sh $H/r24-07b2f11/copy.sh $D; sh $H/r24-07b2f12/copy12.sh $D; python3 - $D/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
sub("return g.rng.chance(h) ? (g.rng.chance(Q.past) ? 2 : 1) :","return g.rng.chance(h) ? (g.rng.chance(Q.past) ? (B3.PAST = B3.PAST || fd.pos, 2) : 1) :")
sub("      if (s && typeof s === 'object') D[pos].at","""      const y = B.spot.by && !OUTF[pos] && B.spot.by[!g.bases[1] && !g.bases[2] ? (g.bases[0] ? 'first' : 'empty') : 'other'][w.bats === 'L' ? 'L' : 'R'][pos];
      if (y && y.length === 3) { const z = spread(g), c = spread(g), u = ncdf(z), a = u < y[0][0] ? y[0] : y[1], q = u < y[0][0] ? u / y[0][0] : (u - y[0][0]) / (1 - y[0][0]); D[pos].at = around(D[pos].at, [1, 1], a[1] + a[3] * nq(q), a[2] + y[2] * c); }
      else if (y) D[pos].at = around(D[pos].at, y, spread(g), spread(g));
      else if (s && typeof s === 'object') D[pos].at""")
sub("  function spread(g) {","""  function ncdf(z) { const t = 1 / (1 + 0.2316419 * Math.abs(z)), d = 0.3989422804 * Math.exp(-z * z / 2) * t * (0.31938153 + t * (-0.356563782 + t * (1.781477937 + t * (-1.821255978 + t * 1.330274429)))); return z > 0 ? 1 - d : d; }
  function nq(p) { let a = -2.5, b = 2.5; for (let i = 0; i < 30; i++) { const m = (a + b) / 2; if (ncdf(m) < p) a = m; else b = m; } return (a + b) / 2; }
  function spread(g) {""")
open(p,'w').write(s)
P
grep -c 'spot.by' $D/js/core/ball.js
