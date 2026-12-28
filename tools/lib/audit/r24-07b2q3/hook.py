# 7b2q3: on a COPY of the game, never on js/ itself: groundBall tells B3.onPick what it chose from, so acted.js can count it. Moves no draw and no play.   python3 -I hook.py COPY
import sys; p=sys.argv[1]+'/js/core/ball.js'; s=open(p).read()
a="      for (const o of options) if (o.margin > askAt(o) && (choice === first || o.b > choice.b)) choice = o;"; assert s.count(a)==1
b="""      const asks = [], r0 = B3.onPick && B3.onPick.drawn();
      for (const o of options) if (o.margin > (asks[asks.length] = askAt(o)) && (choice === first || o.b > choice.b)) choice = o;
      if (B3.onPick) B3.onPick({ pos: fd.pos, on: !!PK, close: close, options: options.map((o, i) => ({ b: o.b, m: o.margin, force: o.force, ask: asks[i] })), to: choice.b, carries3: carries(3), base0: base0, drew: B3.onPick.drawn() - r0 });"""
s=s.replace(a,b); open(p,'w').write(s)
