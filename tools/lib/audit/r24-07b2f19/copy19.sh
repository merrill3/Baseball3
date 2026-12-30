#!/bin/sh
# 7b2f19 (685): after ../r24-07b2f18/copy18.sh: shows a recorder each bounce, and lets it ask the same ball's flight again with the ground's forward push left out (B3.X19: 0 the game as it is, 1 at the first bounce, 2 at every later bounce, 3 at all). Not a lever: only the recorder sets it, after the play. No draw.   sh copy19.sh /root/w/c18 /root/w/c19
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
rm -rf $2; cp -r $1 $2; python3 - $2/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
sub("const o = hop(B, vr, Math.abs(vh), wall ? 0 : rim, r, bounceOf(B, x, y)); vr = o[0];","if (B3.X19 && !wall && rim > vr && (first ? B3.X19 & 1 : B3.X19 & 2)) rim = vr; const o = hop(B, vr, Math.abs(vh), wall ? 0 : rim, r, bounceOf(B, x, y)); if (B3.H19) B3.H19.push([r, t, vr, Math.abs(vh), rim, o[0], o[1]]); vr = o[0];")
sub("  B3.IS18 = infieldStop;\n","  B3.IS18 = infieldStop; B3.F19 = flight; B3.RT19 = reachT;\n"); open(p,'w').write(s)
P
grep -c F19 $2/js/core/ball.js
