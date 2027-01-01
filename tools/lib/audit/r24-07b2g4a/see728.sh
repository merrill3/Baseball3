#!/bin/sh
# 7b2g4a (728): one recorder line more in the scratch copy that ../r24-07b2pt1/reccopy.sh makes (B3.see728: what resolve knew of a swing; draws nothing).   sh ../r24-07b2pt1/reccopy.sh /root/w/rpt && sh see728.sh /root/w/rpt
C=${1:-/root/w/rpt}; case "$(realpath -m $C)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
python3 - $C/js/core/pitch.js <<'P'
import sys; p=sys.argv[1]; s=open(p).read(); a="    out.r = Math.abs(sp) > S.foulLine && la < 10 ? 'F' : 'X';\n"
assert s.count(a)==1 and 'see728' not in s
s=s.replace(a,a+"    if (B3.see728) B3.see728({ R: w.bats === 'R', type: pitch.type, mph: pitch.speed, ins: inside, z: pitch.z, bat: bat, climb: climb, ad: J ? points : NaN, meets: meets, depth: depth, lift: lift, la: la, ev: ev, pull: -pull, tilt: tilt / RAD, hz: hitter.batSpeed });\n")
g="met.la < -90 ? -180 - met.la : met.la, -89, 89) * 10) / 10;\n"; i=s.index(g,s.index('if (glanced || Math.abs(met.la) >= 90) {'))+len(g) # and the balls glanced back, as Savant counts them among the touched (610's tie)
s=s[:i]+"      if (B3.see728) B3.see728({ R: w.bats === 'R', type: pitch.type, mph: pitch.speed, ins: inside, z: pitch.z, bat: bat, climb: climb, ad: J ? points : NaN, meets: meets, depth: depth, lift: met.la - climb, la: out.la, ev: out.ev, pull: NaN, tilt: NaN, hz: hitter.batSpeed, back: 1 });\n"+s[i:]
open(p,'w').write(s)
P
node --check $C/js/core/pitch.js && echo "$C has see728"
