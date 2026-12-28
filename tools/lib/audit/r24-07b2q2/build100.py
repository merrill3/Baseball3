# 7b2q2: the candidate with the floor at home (never under base0), on a copy with build98.py. BALL.two.pick (absent: as it was, no draw), forced runners under two out only: third only for the man who carries the ball there; home and second ask `ask` seconds (+ his own spread `sd`), by who has it; `late`: less asked at home from the 7th on, within a run.   python3 -I build100.py COPY
import sys; p=sys.argv[1]+'/js/core/ball.js'; s=open(p).read()
a="      for (const o of options) if (o.margin > (B.leadMargin !== undefined ? B.leadMargin : 0.12) && (choice === first || o.b > choice.b)) choice = o; // R2.3n1: leadMargin, a test-only key (absent = 0.12)\n"
assert s.count(a)==1
b="""      const PK = W.pick, base0 = B.leadMargin !== undefined ? B.leadMargin : 0.12;
      const close = PK && g.inning >= 7 && Math.abs(g.score[0] - g.score[1]) <= 1;
      const askAt = (o) => {
        if (!PK || !o.force) return base0;
        if (o.b === 3) return carries(3) ? base0 : Infinity;
        if (o.b === 4) return Math.max(base0, PK.home - (close ? PK.late : 0) + PK.homeSd * g.rng.normal(0, 1));
        const x = PK.at[fd.pos];
        return x ? x[0] + x[1] * g.rng.normal(0, 1) : base0;
      };
      for (const o of options) if (o.margin > askAt(o) && (choice === first || o.b > choice.b)) choice = o; // R2.3n1: leadMargin, a test-only key (absent = 0.12)
"""
s=s.replace(a,b); open(p,'w').write(s)
