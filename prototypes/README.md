# Prototypes

Three standalone toys built as side experiments for Diamond Dash. Each folder is a self-contained page (open `index.html` in a browser, no build step, no CDN). Nothing here is wired into the game or the engine; it is reference code for ideas worth bringing in.

Branch: `claude/toys`, cut from `claude/optimistic-rubin-5osy34`. Not for merging into the engine as is.

```
prototypes/
  README.md
  batting-practice/index.html
  spin-lab/index.html, model.js, duel.js
  season-in-our-park/index.html, model.js
```

## batting-practice

A 3D-ish batting practice sim drawn on a 2D canvas, phone-first, with five cameras (batter, catcher, side, overhead, batter POV), a pitcher windup, and tap-to-swing aiming in every direction. Ball physics default to a port of Baseball3's own `pitch.js resolve()` and `ball.js flight()` (constants from `tune.js` and `data.js`), checked against the real engine in Node with zero outcome mismatches; a lighter "Toy" model remains behind a toggle. Pitch flight times use a drag model calibrated to Statcast reaction times (for example 95 mph in about 396 ms with average extension), and the swing clock runs on real time. Stance (sliders), swing path, bat type (wood and aluminum), a zone heat map and an optional coach are all adjustable. The batter's swing was keyed to reference frames of real MLB swings, used for motion only (our own invented player, no likeness, number or logos): it uses published joint-angle keyframes for hip and torso rotation, a weight shift with the hips dropping into the turn, two-bone IK with stable elbow and knee poles, a curved follow-through whose finish follows the swing plane, shaded limbs, depth ordering, and jersey twist folds that show hip-shoulder separation. A full-screen mode enlarges the aiming area and shows exit velocity, launch angle, distance and timing.

## spin-lab

A pitch design lab with its own toy physics (not the engine): set velocity, spin rate, spin efficiency and tilt, and see the movement in inches (league-style tracking convention), the flight from several cameras and how pitches tunnel off each other. It grew into an arsenal builder, an at-bat duel against an invented hitter and a scouting report, with a drawn effects pass (tunnel view, stadium, mitt pop, backwards K).

## season-in-our-park

"His season in our park": replays an invented hitter's last season of batted balls in a different Diamond Dash park (fences, walls and elevation from the league file) and shows how the line changes. It is labelled as a park effect, not a forecast. The idea is to show it first on trade and free-agency screens, which needs every batted ball stored.
