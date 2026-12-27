#!/bin/sh
# 7b2a: a copy of the engine that tells rec7.js what resolve knew.   rec7.sh COPY ; then play in it (play7.sh does)
set -e; C=$1; R=$(cd "$(dirname "$0")/../../../.." && pwd); mkdir -p $C; rm -rf $C/js $C/tools $C/index.html; cp -r $R/js $R/tools $R/index.html $C/
python3 - $C/js/core/pitch.js <<'P'
import sys; p=sys.argv[1]; s=open(p).read()
a="    out.r = Math.abs(sp) > S.foulLine && la < 10 ? 'F' : 'X';\n    return out;\n"; b="if (glanced || Math.abs(met.la) >= 90) { out.r = 'F';"
assert s.count(a)==1 and s.count(b)==1 and s.count("return out; }\n    const ev = evOf(")==1
bat="{ bat: S.dir.per * (front - S.dir.at) + S.dir.foot * inside + S.dir.mean, ins: inside, climb: climb, spot: spot, end: end, front: front, "
s=s.replace(a,a.replace("    return out;\n","    if (B3.dbg) B3.dbg(w, pitch, out, x * H.R, "+bat+"la: la, ev: ev, kept: kept });\n    return out;\n"))
s=s.replace("return out; }\n    const ev = evOf(","if (B3.dbg) B3.dbg(w, pitch, out, x * H.R, "+bat+"la: out.la, ev: out.ev, kept: NaN }); return out; }\n    const ev = evOf(")
open(p,'w').write(s)
P
