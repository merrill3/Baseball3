#!/bin/sh
# 7b2f6 (567): a scratch copy of the engine whose infielder takes the candidates' words in BALL.way (none given: today's code to the digit). Nothing in js/ changes.   sh copy66.sh COPY
#   one: true          one pair of legs: a ball he couldn't stop by BALL.after he can't pick up past the infield on quicker legs either
#   past: s            a grounder nobody stopped: an infielder needs this many seconds more to have it past the infield (he was beaten to it)
#   keep: [most, share, la]  he takes the ball where he has `most` seconds to spare, or `share` of the most he could have, not at the first point; la: only on balls launched above it
#   away: s            seconds more for his throw to first for each foot of his run that went away from first (less, toward it)
#   turn: s            seconds more for his throw to first for each foot he went to the side toward third (less, toward first)
#   toFirst: { POS: n } a foot to the first-base side counts as n feet for him (after's number: toward third)
#   hands: s           seconds quicker to let go
#   start: [tau, late] his start an exponential of tau seconds, his first step `late` seconds later (infielders on grounders)
#   dive: ft           the dive on grounders
set -e; H=$(cd "$(dirname "$0")" && pwd); rm -rf $1; sh $H/../r24-07b2f2b/copy.sh $1; python3 -I $H/way.py $1/js/core/ball.js; python3 -I $H/way.py --tune $1/js/core/tune.js; sed "s#rows.push(\[i, CODE.indexOf(q.code), had, t, h\[1\], h\[2\], q.sp#rows.push([i, CODE.indexOf(q.code), had, t, h[1], h[2], (B3.see66 || {}).tb || 0#; s#const run = g.teams#B3.see66 = {}; const run = g.teams#; s#e && e.dive ? 1 : 0, q.caught ? 1 : 0#e \&\& e.dive ? 1 : 0, (B3.see66.how || 0)#; s#best\[5\], best\[6\], 0, e#best[5], (B3.see66.go || 0), 0, e#" $H/../r24-07b2f-reach/toss43.js > $H/toss66.js; grep -c "see66" $H/toss66.js
