#!/bin/sh
# 7b2f10 (654): the one-line counter in a SCRATCH copy (never the repository): in hot(), by BALL.quick, who a ball got by is written to B3.PAST.   sh past.sh COPY
f=$1/js/core/ball.js; case "$(realpath $f)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
grep -q B3.PAST $f || sed -i 's/? (g.rng.chance(Q.past) ? 2 : 1) : 0;/? (g.rng.chance(Q.past) ? (B3.PAST = B3.PAST || fd.pos, 2) : 1) : 0;/' $f; grep -c B3.PAST $f
