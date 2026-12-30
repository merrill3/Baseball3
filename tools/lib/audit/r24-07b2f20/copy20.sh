#!/bin/sh
# 7b2f20 (688): a new scratch copy, after ../r24-07b2f19/copy19.sh, with two levers, both off when left out (not a draw more).   sh copy20.sh /root/w/c19 /root/w/c20
# BALL.push = { rim, grip, fwd, share } (use at most two): what the ground may add to a ball's forward speed at a bounce, only when its topspin is faster than the ball itself (hop(): slip under 0). rim: the rim speed (ft/s) the ground feels at most; grip: friction against topspin, at most grip x (1 + up) x the downward speed;
#   fwd: at most this share of the forward speed coming in; share: of the push, how much is kept. A ball the ground holds back is not touched.
# BALL.misplay.C = { slow } and BALL.misplay.P.slow: that man's flat chance of a misplay on a ball under 60 mph, in place of at x e^(ev ..). The catcher's time and err are the infielders', the pitcher's his own.
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
rm -rf $2; cp -r $1 $2; python3 - $2/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
sub("d = Math.sign(slip) * Math.min(2 / 7 * Math.abs(slip), B.bounceFric * up * vh);\n","""PU = slip < 0 ? B3.PU20 || B.push : null;
    let d = Math.sign(slip) * Math.min(2 / 7 * Math.abs(slip), B.bounceFric * up * vh);
    if (PU) {
      if (PU.rim !== undefined) d = Math.max(d, Math.min(0, 2 / 7 * (vr - PU.rim)));
      if (PU.grip !== undefined) d = Math.max(d, -PU.grip * up * vh);
      if (PU.fwd !== undefined) d = Math.max(d, -PU.fwd * Math.abs(vr));
      if (PU.share !== undefined) d *= PU.share;
    }
""")
sub("g.rng.chance(Math.min(0.9, MY.at * Math.exp(M.ev * (c.ev - 90) / 10) * fd.hands","g.rng.chance(Math.min(0.9, (SL !== undefined && c.ev < 60 ? SL : MY.at * Math.exp(M.ev * (c.ev - 90) / 10)) * fd.hands")
sub("M.P ? M.P : M; let lost = 0;","M.P ? M.P : M, SL = !M ? undefined : fd.pos === 'P' ? M.P && M.P.slow : fd.pos === 'C' ? M.C && M.C.slow : undefined; let lost = 0;")
sub("  B3.IS18 = infieldStop;","  B3.TT20 = throwTime; B3.IS18 = infieldStop;")
open(p,'w').write(s)
P
grep -c 'PU20\|SL !==\|TT20' $2/js/core/ball.js
