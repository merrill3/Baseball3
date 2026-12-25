# The joint build's trial lever on 4b15e's copy (after lever15e.py), off until set (state.md 512).   python3 lever04jb.py COPY
#   BALL.liftPow: lift (up and sideways) x (dragRef / speed)^this; .5: speed to the power 1.5. 0: as before.   BALL.dragSd: a ball's own drag x (1 + dragSd z), z drawn with the contact (contact.dragZ).
#   SWING.hit.edge: { over, pow }: off the centre a ball keeps the collision's own speed (hh.ev / h0.ev), nothing more; over the ball it keeps x (1 - over x inches^pow) besides (at most most). Off with it: off, over (the old), near.loss.
import sys
C=sys.argv[1]
def f(n,E):
    p=f'{C}/js/core/{n}.js'; j=open(p).read()
    for a,b in E: assert j.count(a)==1,(n,j.count(a),a[:90]); j=j.replace(a,b)
    open(p,'w').write(j)
f('ball',[("up = land ? 0 : lift, base","side2 = B.liftPow ? Math.pow(B.dragRef / Math.max(s, 20), B.liftPow) : 1, up = land ? 0 : lift * side2, base"),("const d = turn * (land ? V.hop : 1) * s * dt","const d = turn * (land ? V.hop : side2) * s * dt"),("more = 1 + V.drag * S / g;","more = (1 + V.drag * S / g) * (1 + (B.dragSd || 0) * (c.dragZ || 0));")])
f('pitch',[("const lossOff = HT ? Math.min(0.95,","const lossOff = HT && HT.edge ? clamp(1 - (1 - Math.min(0.95, sq * HT.off * Math.pow(Math.max(0, 1 - hh.ev / h0.ev), HT.edge.lose || 1))) * (xh < 0 ? 1 - Math.min(HT.edge.most, sq * HT.edge.over * Math.pow(-xh * HT.R, HT.edge.pow)) : 1), 0, 0.95) : HT ? Math.min(0.95,"),("out.contact.cutZ = Math.round(r.normal(0, 1) * 1000) / 1000; }","out.contact.cutZ = Math.round(r.normal(0, 1) * 1000) / 1000; if (T().BALL.dragSd) out.contact.dragZ = Math.round(r.normal(0, 1) * 1000) / 1000; }")])
#   BALL.fence: [[degrees from center, feet], ..]: every fence moved so far (a shown arm only: our parks' gaps are 5 to 7 ft deeper than MLB's; state.md 512).
f('data',[("  function fenceAt(sp, park) {","  function fenceAt(sp, park) { const M = B3.tune.BALL.fence, d = fence0(sp, park); return M ? d + interp(M, Math.min(45, Math.abs(sp))) : d; }\n  function fence0(sp, park) {")])
