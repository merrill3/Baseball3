#!/bin/sh
# 7b2f38b (707b): a new scratch copy after ../r24-07b2f37/copy37.sh. Lever, off when left out (not a draw more).   sh copy38.sh /root/w/c37 /root/w/c38
# BALL.two.err {"four": [e, bag, far, bat], "P": [..]}: when the flat failure (BALL.two.fail, failP) takes the out at second: e, the chance it is an error; of those, bag, the chance the man at
# the bag is charged (else the man who had the ball), and far, the chance every runner takes one base more (the one from first is on third); of the far, bat, the chance the batter takes second.
# The error is play.err, as the relay's is; the play stays a fielder's choice with nobody out; the runner from first is always listed as moved by it. With the lever, the code's own wild
# feed (ERR.throw) isn't drawn where the flat failure acts: a force at second under two outs, a fed ball, by P, 1B, 2B, 3B or SS. Every other throw keeps it.
# tools/lib/gamecheck.js: a fielder's choice with an error may have no out (the port needs this too).
# S38 shows a recorder, lever or not: did the flat failure act, and who was charged (0 nobody, 1 the man who had the ball, 2 the man at the bag). Draws nothing.
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
set -e; rm -rf $2; cp -r $1 $2; python3 - $2/js/core/ball.js $2/tools/lib/gamecheck.js <<'P'
import sys
def put(p,L):
    s=open(p).read()
    for a,b in L: assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    open(p,'w').write(s)
put(sys.argv[1],[
("    if (!carries(choice.b) && g.rng.chance(E.throw * fd.hands * throwD / 100 * (stop.dive ? E.hard : 1))) {\n",
"""    const flat = fd.pos === 'P' ? W.failP : F31 || fd.pos === '1B' ? W.fail : 0; B3.S38 = null;
    const FE = W.err && flat && !twoOut && choice.b === 2 && choice.force && !carries(2) ? (fd.pos === 'P' ? W.err.P : W.err.four) : null;
    if (!carries(choice.b) && !FE && g.rng.chance(E.throw * fd.hands * throwD / 100 * (stop.dive ? E.hard : 1))) {
"""),
("    const flat = fd.pos === 'P' ? W.failP : F31 || fd.pos === '1B' ? W.fail : 0;\n    const noOut","    const noOut"),
("    if (noOut) firstOut = false;\n","""    if (noOut) firstOut = false;
    let ferr = null, fbat = false; // the failed feed's error
    if (noOut && FE && g.rng.chance(FE[0])) {
      ferr = { pos: g.rng.chance(FE[1]) ? cover(D, 2, [fd.pos]).fd.pos : fd.pos, bases: 1, adv: [], scored: [], far: g.rng.chance(FE[2]) };
      fbat = ferr.far && g.rng.chance(FE[3]);
      S.event(choice.tBall, 'error', { pos: ferr.pos });
    }
    B3.S38 = [noOut ? 1 : 0, ferr ? (ferr.pos === fd.pos ? 1 : 2) : 0];
"""),
("    const rerr = relay && relay.err;\n    if (rerr) {\n","    const rerr = ferr || (relay && relay.err);\n    if (rerr && (!ferr || ferr.far)) {\n"),
("      if (2 < last) { batterTo = 2; rerr.adv.push(0); }\n    }\n","      if (2 < last && (!ferr || fbat)) { batterTo = 2; rerr.adv.push(0); }\n    }\n    if (ferr && ferr.adv.indexOf(1) < 0) ferr.adv.push(1);\n"),
("rerr ? { err: rerr } : noOut","ferr ? { err: ferr, noOut: true } : rerr ? { err: rerr } : noOut"),
])
put(sys.argv[2],[("if (e.out !== 1) bad('an error on a relay with '","if (e.out !== 1 && e.out !== 0) bad('an error on a relay with '")])
P
grep -c 'ferr\|S38' $2/js/core/ball.js
