#!/bin/sh
# 7b2b: rec7.sh for the foul branch as it is now (its return stands on a line of its own).   rec.sh COPY ; then COPY=.. sh ../r24-07b2a/play7.sh DIR ARM LEVERS SEED ..
set -e; C=$1; R=$(cd "$(dirname "$0")/../../../.." && pwd); mkdir -p $C; rm -rf $C/js $C/tools $C/index.html; cp -r $R/js $R/tools $R/index.html $C/
python3 - $C/js/core/pitch.js <<'P'
import sys; p=sys.argv[1]; s=open(p).read()
a="    out.r = Math.abs(sp) > S.foulLine && la < 10 ? 'F' : 'X';\n    return out;\n"; b="      return out;\n    }\n    const ev = evOf("
assert s.count(a)==1 and s.count(b)==1
bat="{ bat: S.dir.per * (front - S.dir.at) + S.dir.foot * inside + S.dir.mean, ins: inside, climb: climb, spot: spot, end: end, front: front, "
s=s.replace(a,a.replace("    return out;\n","    if (B3.dbg) B3.dbg(w, pitch, out, x * H.R, "+bat+"la: la, ev: ev, kept: kept });\n    return out;\n"))
s=s.replace(b,"      if (B3.dbg) B3.dbg(w, pitch, out, x * H.R, "+bat+"la: out.la, ev: out.ev, kept: NaN });\n"+b)
open(p,'w').write(s)
P
# EXACT=1: place()'s own middle, spread, quantile and edge squeeze go in the columns hin, spot, kept and end, so that another bell can be told exactly (g5.py)
[ -z "$EXACT" ] || python3 - $C <<'P'
import sys; c=sys.argv[1]; p=c+'/js/core/pitch.js'; s=open(p).read(); a="    let v = m + s * L.qnorm("; assert s.count(a)==1; s=s.replace(a,"    B3.pl = [m, s, q, H.draw ? Math.pow(w.b.bat.contactSd / T().BAT.contactSd / H.draw.mid, H.draw.pow) : 1];\n"+a); open(p,'w').write(s)
p=c+'/tools/lib/audit/r24-07b2a/rec7.js'; s=open(p).read(); a="e.kept, e.spot, e.end, p.haa * (w.bats === 'R' ? -1 : 1)"; assert s.count(a)==1; open(p,'w').write(s.replace(a,"B3.pl[2], B3.pl[1], B3.pl[3], B3.pl[0]"))
P
