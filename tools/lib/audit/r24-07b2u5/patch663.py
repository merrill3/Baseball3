# 7b2u5: on the recording copy only (never the repository's js/): stealMargin hands its pieces to B3.hook663 when there is one. Changes no number and draws nothing.   python3 -I patch663.py COPY
import sys; p=sys.argv[1]+'/js/core/ball.js'; s=open(p).read(); a="    return tBall + B.tag - tRun;\n"
if 'hook663' not in s:
    assert s.count(a)==1; open(p,'w').write(s.replace(a,"    if (B3.hook663 && !seen) B3.hook663(rn.id, c.id, [ST.delivery, ms / 1000, c.xfer, throwTime(dist(c.at, base(from + 1)), c.arm), B.tag, cv.t, tFlat, tRun, c.arm, st.lead, st.jump, run.speed]);\n"+a))
