# 7b2q9, a scratch copy only (after r24-07b2q7/build642.py): two keys more in BALL.second2, `clock` and `turn` (both absent: second2 as it was). At short alone, his log-odds of going move by `clock` for each second the ball beats him to third by (the log's F: the game's true seconds), and short's own line by direction moves by `turn` (at KI's knots), so that short's share by direction stays. Sizes: r24-07b2q8/out/reach.txt. Draws nothing more.   python3 -I build646.py COPY
import sys; r=sys.argv[1]+'/js/core/'; s=open(r+'ball.js').read()
def put(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
put("function go2Of(rn, pos, dir) {","function go2Of(rn, pos, dir, late) { // late: the seconds the ball beats him to third by")
put(" / Math.log(T().RATE.run.judge[2]) + N.own * u;"," / Math.log(T().RATE.run.judge[2]) + N.own * u +\n      (N.clock && pos === 'SS' ? N.clock * late + curve(N.KI.map((x, j) => [x, N.turn[j]]), dir) : 0);")
put("go2Of(rn, fd.pos, S.dir))","go2Of(rn, fd.pos, S.dir, runT(rn, 3) - ballAt(3) - B.tag))")
open(r+'ball.js','w').write(s)
t=open(r+'tune.js').read(); a="look, hole, cut, ask, sd }"; assert t.count(a)==1; open(r+'tune.js','w').write(t.replace(a,a+"; 7b2q9: and clock, turn (short alone)"))
