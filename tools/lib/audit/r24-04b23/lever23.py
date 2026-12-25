# 4b23's lever on 515's copy (after lever06.py), off until set (state.md 516).   python3 lever23.py COPY
#   SWING.along, one place along the bat for each ball hit, drawn once, used by the exit speed, the miss and the direction:
#     reach: [share, power, inside, z]: the inches a timing error comes to: share x (86 / mph)^power; a pitch a foot farther inside is met `inside` in farther out front, a low one by `z` x SWING.hit.deep for a foot.
#     place = at + per x (depth - 30) - foot x feet inside - up x feet above 2.4 + sd x a draw.  Early: farther out, the bat has turned past the ball. Late: nearer the hands.
#     hand: [size, from, power]: exit speed lost short of `from`: size x (inches / 10)^power.
#     end: [middle, width]: the bat's end, share E = 1 / (1 + e^-((place - middle) / width)). There the ball loses `lose` x E of its exit speed, the bat passes `over` x E in farther over it, the miss's spread grows by `wide` x E,
#       and the ball no longer goes where the bat points: its direction moves E of the way to `to` degrees pulled and scatters `loose` x E degrees more.
#     climb: [rise, fall, from]: in farther under the ball for each inch out front (20 either way); past `from` in the bat has begun to climb over it, `fall` in an inch.
#     turn: degrees more pulled for each spread of the same draw.
#   On, these go: SWING.bar (loss, pow, sd, perMs, perFt, jam), effortBar, early, timeLoss, lateLoss.   .s12's nbar column then holds the place; .s16's depth is the new one.
import sys
C=sys.argv[1]; p=f'{C}/js/core/pitch.js'; j=open(p).read()
for a,b in [
 ("  function place(H, w, pitch, off, mean, sd, radius, dep) {","  function place(H, w, pitch, off, mean, sd, radius, dep, more, wider) {"),
 ("Math.pow(clamp(dep - H.bowat, -18, 18), 2) - 65) / 100 : 0), sH = H.s * w.b.bat.launchK / T().BAT.launchK,","Math.pow(clamp(dep - H.bowat, -18, 18), 2) - 65) / 100 : 0) + (more || 0), sH = H.s * (wider || 1) * w.b.bat.launchK / T().BAT.launchK,"),
 ("    const dH0 = HT ? depthOf(tm) : null, dH = dH0 === null ? 30 : dH0 - HT.back - HT.deep['FF SI FC SL ST CU CH FS'.split(' ').indexOf(pitch.type)] * clamp(pitch.z - 2.4, -1.2, 1.2);",
"""    const AL = HT && S.along || null, inAL = w.bats === 'R' ? -pitch.x : pitch.x, dT = HT ? depthOf(tm) : null, dH0 = AL ? 30 + ((dT === null ? 30 : dT) - 30) * AL.reach[0] * Math.pow(86 / pitch.speed, AL.reach[1]) + AL.reach[2] * inAL : dT;
    const dH = dH0 === null ? 30 : dH0 - HT.back - (AL ? AL.reach[3] : 1) * HT.deep['FF SI FC SL ST CU CH FS'.split(' ').indexOf(pitch.type)] * clamp(pitch.z - 2.4, -1.2, 1.2);
    // Where along the bat the ball is met, inches from the body (SWING.along): an early bat has turned past the ball and meets it toward its end, a late one toward the hands.
    const aDep = AL ? dH + HT.back : 30, zAL = AL ? r.normal(0, 1) : 0, spot = AL ? AL.at + AL.per * (aDep - 30) - AL.foot * inAL - AL.up * (pitch.z - 2.4) + AL.sd * zAL : 0, endAL = AL ? 1 / (1 + Math.exp(-(spot - AL.end[0]) / AL.end[1])) : 0;"""),
 ("e.mean, e.sd * ef, radius, dH) : 0,","e.mean, e.sd * ef, radius, dH, AL ? AL.over * endAL + AL.climb[1] * Math.max(0, aDep - AL.climb[2]) - AL.climb[0] * clamp(aDep - 30, -20, 20) : 0, AL ? 1 + AL.wide * endAL : 1) : 0,"),
 ("      const lossBar = Math.min(0.9, sq * B.loss","      const lossBar = AL ? Math.min(0.9, sq * (AL.hand[0] * Math.pow(Math.max(0, AL.hand[1] - spot) / 10, AL.hand[2]) + AL.lose * endAL)) : Math.min(0.9, sq * B.loss"),
 ("along, sq, inside, nBar, tm,","along, sq, inside, AL ? spot : nBar, tm,"),
 ("const ev = evOf(r.normal(0, B.sd *","const ev = evOf(AL ? 0 : r.normal(0, B.sd *"),
 ("DR.in * inside + S.pathPull * path;","DR.in * inside + S.pathPull * path, midA = AL ? mid - endAL * (mid - AL.to) + AL.turn * zAL * (1 - endAL) : mid;"),
 ("Math.hypot(DR.bat * DR.batSd, (DR.sd","Math.hypot(DR.bat * DR.batSd * (1 - endAL), AL ? AL.loose * endAL : 0, (DR.sd"),
 ("away15 = -mid + (","away15 = -midA + ("),
]:
    assert j.count(a)==1,(j.count(a),a[:90]); j=j.replace(a,b)
open(p,'w').write(j)
