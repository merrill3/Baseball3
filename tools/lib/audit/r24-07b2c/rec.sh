#!/bin/sh
# 7b2c: a copy of the engine that tells rec.js what resolve knew.   rec.sh COPY ; play.sh then plays in it
set -e; C=$1; R=$(cd "$(dirname "$0")/../../../.." && pwd); mkdir -p $C; rm -rf $C/js $C/tools $C/index.html; cp -r $R/js $R/tools $R/index.html $C/
python3 - $C/js/core/pitch.js <<'P'
import sys; p=sys.argv[1]; s=open(p).read()
say="if (B3.dbg) B3.dbg(w, pitch, out, { ad: S.dir.per * (front - S.dir.at) + S.dir.foot * inside + S.dir.mean, ins: inside, climb: climb, met: met, square: square, bat: bat, glanced: glanced, spot: spot, end: end, x: x * H.R, front: front, fall: fall, spin: spin, sq: sq, paid: paid, along: along, top: top });\n"
a="    out.r = Math.abs(sp) > S.foulLine && la < 10 ? 'F' : 'X';\n    return out;\n"; b="      return out;\n    }\n    if (H.slip && x < 0)"; m="    let v = m + s * L.qnorm("
assert s.count(a)==1 and s.count(b)==1 and s.count(m)==1
s=s.replace(a,a.replace("    return out;\n","    "+say+"    return out;\n")).replace(b,"      "+say+b).replace(m,"    B3.pl = [m, s, q, H.draw ? Math.pow(w.b.bat.contactSd / T().BAT.contactSd / H.draw.mid, H.draw.pow) : 1];\n"+m)
open(p,'w').write(s)
P
