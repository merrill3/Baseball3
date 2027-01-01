#!/bin/sh
# 7b2f33 (702): a new scratch copy after ../r24-07b2f31/copy31.sh. Levers, all off when left out (not a draw more).   sh copy33.sh /root/w/c31 /root/w/c33
# BALL.two.know: the share of this runner's own sprint second, third and short know when they choose second on a force under two outs (the rest: RUN.speed, the average). The choice only; the race keeps his true time.
# BALL.two.lostFC: true: a force at second lost in the race is a fielder's choice when the ball would have beaten the batter to first, else a single as before (700a).
# S33 shows a recorder, with a man on first: his speed at contact, the margin as seen, the margin at first, and whether a lost race was scored a fielder's choice. Draws nothing.
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
set -e; rm -rf $2; cp -r $1 $2; python3 - $2/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read()
for a,b in [
("    B3.S31 = null;\n    const options = [];\n","""    B3.S31 = null; B3.S33 = null;
    const KN = F31 && !twoOut ? W.know : undefined, avgRun = T().RUN.speed;
    const options = [];
"""),
("      options.push({ i: i, b: b, rn: rn, tBall: tBall, margin: runT(rn, b) - (tBall + tag), force: forced[i] });\n",
"""      options.push({ i: i, b: b, rn: rn, tBall: tBall, margin: runT(rn, b) - (tBall + tag), force: forced[i] });
      const op = options[options.length - 1];
      op.seen = KN === undefined || b !== 2 || !forced[i] ? op.margin : arrive({ from: rn.from, run: { speed: avgRun + KN * (rn.run.speed - avgRun) } }, b, tGo(rn), rn.s0, rn.v0) - (tBall + tag);
      if (i === 0) B3.S33 = [rn.v0, op.seen];
"""),
("if (o.margin > askAt(o) && (choice","if (o.seen > askAt(o) && (choice"),
("    let relay = null;\n    if (firstOut) {\n","""    const lostFC = !!(W.lostFC && !firstOut && !noOut && choice.b === 2 && choice.force && first.margin > 0); // the race lost, the batter was there to be had
    if (B3.S33) B3.S33.push(first.margin, lostFC ? 1 : 0);
    let relay = null;
    if (firstOut) {
"""),
("    else if (runnerOut || noOut) code = 'FC';\n","    else if (runnerOut || noOut || lostFC) code = 'FC';\n"),
("noOut ? { noOut: true } : {});","noOut || lostFC ? { noOut: true } : {});")]:
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
open(p,'w').write(s)
P
grep -c 'lostFC\|S33\|KN' $2/js/core/ball.js
