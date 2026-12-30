#!/bin/sh
# 7b2f17 (681): a new scratch copy where the pitcher can have his own misplay: BALL.misplay.P = { at, time } in place of the infielders' at and time (and err, only if given: round 2 sets it to 0, a rule, not a number fitted); ev, err, Hands and the cap stay. Without P: 7b2f15's copy, not a draw more.   sh copy17.sh /root/w/c15 /root/w/c17
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
H=$(cd "$(dirname "$0")" && pwd); D=$2; rm -rf $D; cp -r $1 $D; mkdir -p $D/tools/lib/audit/r24-07b2f16; cp $H/../r24-07b2f16/rec16.js $D/tools/lib/audit/r24-07b2f16/; python3 - $D/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
sub("const M = B.misplay; let lost = 0;","const M = B.misplay, MY = M && fd.pos === 'P' && M.P ? M.P : M; let lost = 0;")
sub("Math.min(0.9, M.at * Math.exp(","Math.min(0.9, MY.at * Math.exp(")
sub("lost = -M.time * Math.log(","lost = -MY.time * Math.log(")
sub("g.rng.chance(M.err)","g.rng.chance(MY.err === undefined ? M.err : MY.err)")
open(p,'w').write(s)
P
grep -c 'MY = M' $D/js/core/ball.js
