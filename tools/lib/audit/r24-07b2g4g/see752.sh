#!/bin/sh
# 7b2g4g (752): on the scratch copy of see737.sh: a missed swing is given out too (B3.miss752), with what a touched ball's row holds as far as a miss has it, and the push. No draw.   sh see752.sh /root/w/rpt
C=${1:-/root/w/rpt}; case "$(realpath -m $C)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
python3 - $C/js/core/pitch.js <<'P'
import sys; p=sys.argv[1]; s=open(p).read(); assert 'miss752' not in s
def lift(a,b): i=s.index(a); return s[i:s.index(b,i)]
# the engine's own lines for the depth and the meeting place, lifted whole into the miss's own block
body=lift("    const inside = w.bats === 'R' ? -pitch.x : pitch.x; // feet toward the batter\n","    // Where the bat meets it for its two angles")+lift("    const J = S.bat, lefty","    // 7b2g1n (state.md 581, 586)")
assert 'r.normal' not in body and 'r.chance' not in body and 'r.next' not in body
a="    if (Math.abs(tm) > S.missMs || Math.abs(off) > reach) return out; // whiff\n"; assert s.count(a)==1
s=s.replace(a,"    B3.push752 = push;\n    if (Math.abs(tm) > S.missMs || Math.abs(off) > reach) { if (B3.miss752) {\n"+body+"""      const N = NaN;
      B3.miss752([w.bats === 'R' ? 1 : 0, 'FF SI FC SL ST CU CH FS'.split(' ').indexOf(pitch.type), pitch.speed, inside, pitch.z, pitch.vaa, pitch.vz, bat, dv, over(S.batSd * z - lost + W.late[i] * soft(tm - W.from[i]) + W.early[i] * soft(W.back[i] - tm + W.from[i])) + dv - over(S.batSd * z - lost), N, meets, out0, N, N, N, N, off, mean, wide, reach, e.mean, N, hitter.launchK, hitter.contactSd, N, N, N, hitter.batSpeed, N, N, N, N, N, tm], Math.abs(tm) > S.missMs ? 1 : 0);
    } return out; } // whiff
""")
open(p,'w').write(s)
P
node --check $C/js/core/pitch.js && echo "$C has see752"
