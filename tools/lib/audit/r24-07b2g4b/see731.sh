#!/bin/sh
# 7b2g4b (731): on the scratch copy of see728.sh, recorder lines only (no draw): the engine's own steer given out (B3.steer731), its branch (B3.tap731), and the inputs 728 didn't keep.   sh see731.sh /root/w/rpt
C=${1:-/root/w/rpt}; case "$(realpath -m $C)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
python3 - $C/js/core/pitch.js <<'P'
import sys; p=sys.argv[1]; s=open(p).read()
def put(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
put("p = r.normal(Y.mid, Y.sd);\n","p = r.normal(Y.mid, Y.sd), B3.stray731 = 1;\n")
put("    const Y = C.stray;\n","    const Y = C.stray; B3.stray731 = 0;\n")
put("    let q0 = p;\n","    let q0 = p; if (B3.tap731) B3.tap731(mid, y, p, B3.stray731);\n")
put("  function resolve(g, pitch, swing) {\n","  B3.steer731 = steer;\n  function resolve(g, pitch, swing) {\n")
a="tilt: tilt / RAD, hz: hitter.batSpeed });\n"; put(a,a.replace(" });",", path: S.pathPull * path, wild: hitter.sprayNoise / T().BAT.sprayNoise, lost: clamp(1 - ev / (1.23 * bat + 0.2116 * pitch.speed), 0, 0.7) });"))
open(p,'w').write(s)
P
node --check $C/js/core/pitch.js && echo "$C has see731"
