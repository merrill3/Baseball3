# 4b15's trial levers on 4b21's copy, off until set, and a recorder.   python3 lever15.py COPY      (after r24-04b22/copy.sh and r24-04b21b/lever21b.py)
#   SWING.evPull (degrees toward the pull side for each 10 mph of exit speed over evPullAt): a ball met well goes where the bat was heading, a mishit slides off it to the other side.
#   SWING.offPull (degrees toward the other side for each degree the ball leaves above the bat's own path, both ways, held to offPullCap): the bat's barrel hangs below the hands, so a ball met under its centre slides the other way and one met over it is pulled. In place of sprayAng, sprayLA and sprayTop.
#   SWING.depthLine { per, at }: degrees toward the pull side for each inch the bat meets the ball farther in front than `at`. In place of SWING.depthPull's twelve numbers.
#   SWING.swingLA: null, or { per, z }: the bat's own upward angle by depth and height, for offPull only.
#   SWING.topLoose (0 to 1): the share of depth's and place's pull that a ball topped 40 degrees under 10 no longer follows (growing evenly from 10 degrees down): a chopper hardly follows the bat.
#   B3.s15 (hook15.js writes it): one row a ball met fair, before it is sorted into fair and foul by its direction.
import sys
C=sys.argv[1]; p=f'{C}/js/core/pitch.js'; j=open(p).read()
def ed(a,b):
    global j; assert j.count(a)==1,(j.count(a),a[:80]); j=j.replace(a,b)
ed("    const byTime = depth !== null && S.depthPull ?","    const byTime = depth !== null && S.depthLine ? -S.depthLine.per * (depth - S.depthLine.at) : depth !== null && S.depthPull ?")
ed("S.pullAt0 - S.pathPull * path + byTime - S.insidePull * inside +","S.pullAt0 - S.pathPull * path + (1 - (S.topLoose ? S.topLoose * clamp((10 - la) / 40, 0, 1) : 0)) * (byTime - S.insidePull * inside) +")
ed("S.sprayAng * clamp(la - S.sprayMid, -30, 30) + r.normal(0, noise);","""S.sprayAng * clamp(la - S.sprayMid, -30, 30) + (S.offPull ? S.offPull * clamp(la - S.attack - S.pathLA * path - (depth !== null && S.aimLA ? S.aimLA * (depth - 30) : 0), -S.offPullCap, S.offPullCap) : 0) - (S.evPull ? S.evPull * (ev - S.evPullAt) / 10 : 0) + (B3.n15 = r.normal(0, noise));
    (B3.s15 = B3.s15 || []).push(B3.s9 ? B3.s9.length / 18 : 0, ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'].indexOf(pitch.type), g.balls, g.strikes, w.bats === 'L' ? 1 : 0, pitch.speed, inside, pitch.z, offQ, u, lift, la, ev, top, depth === null ? NaN : depth, tm, path, B3.n15, noise, pull);""")
open(p,'w').write(j); t=f'{C}/js/core/tune.js'; s=open(t).read(); a="    near: null, squareOff: 0, // 4b21\n"; assert s.count(a)==1; open(t,'w').write(s.replace(a,a+"    evPull: 0, evPullAt: 88, offPull: 0, offPullCap: 60, depthLine: null, aimLA: 0, topLoose: 0, // 4b15\n"))
