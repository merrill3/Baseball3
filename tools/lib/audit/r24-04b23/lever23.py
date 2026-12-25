# 4b23's lever on 515's copy (after lever06.py), off until set (state.md 516).   python3 lever23.py COPY
#   SWING.along: one place along the bat for each ball hit, inches from the body, drawn once and used for the exit speed and for the miss:
#     place = at + per x (depth - 30) - foot x feet inside - up x feet above 2.4 + sd x a draw.  Early: farther out, the bat has turned past the ball. Late: nearer the hands.
#     hand: [size, from, power]: exit speed lost short of `from`: size x (inches / 10)^power.   end: [size, middle, width]: lost toward the bat's end, size / (1 + e^-((place - middle) / width)).
#     over: { from, per, wide, rise }: each inch past `from` the bat passes `per` inches farther over the ball and its spread grows by the share `wide`; rise: inches farther under the ball for each inch out front (20 either way).
#   On, these go: SWING.bar (loss, pow, sd, perMs, perFt, jam), effortBar, early, timeLoss, lateLoss.   .s12's nbar column then holds the place.
import sys
C=sys.argv[1]; p=f'{C}/js/core/pitch.js'; j=open(p).read()
for a,b in [
 ("  function place(H, w, pitch, off, mean, sd, radius, dep) {","  function place(H, w, pitch, off, mean, sd, radius, dep, more, wider) {"),
 ("Math.pow(clamp(dep - H.bowat, -18, 18), 2) - 65) / 100 : 0), sH = H.s * w.b.bat.launchK / T().BAT.launchK,","Math.pow(clamp(dep - H.bowat, -18, 18), 2) - 65) / 100 : 0) + (more || 0), sH = H.s * (wider || 1) * w.b.bat.launchK / T().BAT.launchK,"),
 ("    const xh = HT ? place(HT, w, pitch, whole ? offC : off, e.mean, e.sd * ef, radius, dH) : 0,","""    // Where along the bat the ball is met, inches from the body (SWING.along): an early bat has turned past the ball and meets it toward its end, a late one toward the hands.
    const AL = HT ? S.along : null, aDep = dH0 === null ? 30 : dH0, spot = AL ? AL.at + AL.per * (aDep - 30) - AL.foot * (w.bats === 'R' ? -pitch.x : pitch.x) - AL.up * (pitch.z - 2.4) + r.normal(0, AL.sd) : 0, far = AL ? Math.max(0, spot - AL.over.from) : 0;
    const xh = HT ? place(HT, w, pitch, whole ? offC : off, e.mean, e.sd * ef, radius, dH, AL ? AL.over.per * far - AL.over.rise * clamp(aDep - 30, -20, 20) : 0, AL ? 1 + AL.over.wide * far : 1) : 0,"""),
 ("      const lossBar = Math.min(0.9, sq * B.loss","      const lossBar = AL ? Math.min(0.9, sq * (AL.hand[0] * Math.pow(Math.max(0, AL.hand[1] - spot) / 10, AL.hand[2]) + AL.end[0] / (1 + Math.exp(-(spot - AL.end[1]) / AL.end[2])))) : Math.min(0.9, sq * B.loss"),
 ("along, sq, inside, nBar, tm,","along, sq, inside, AL ? spot : nBar, tm,"),
 ("const ev = evOf(r.normal(0, B.sd *","const ev = evOf(AL ? 0 : r.normal(0, B.sd *"),
]:
    assert j.count(a)==1,(j.count(a),a[:90]); j=j.replace(a,b)
open(p,'w').write(j)
