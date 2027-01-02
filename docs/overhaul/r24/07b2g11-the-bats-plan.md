# The bat's plan (7b2g11): what the swing's contact still gets wrong, as causes, and the order to mend it

**The architect's paper, Jan 2, 2027. DRAFT until two independent readers have tried to break it (`state.md` 754). No build is briefed from a draft.** It gathers `state.md` 596 to 604a (the jam, on paper), 734a, 737c, 749a, 750a and 752a. Every line is marked *measured* (with its report) or *hypothesis* (charter 5.11 R3: a hypothesis is a sandbox's question, never a build's input). All of it is Claude's default unless it says owner's choice.

## 1. What the engine does today (read whole, `js/core/pitch.js` 488 to 626)
One swing draws, independently: its timing error `tm`; its "where" error `off` (inches over or under the ball, spread `wide`); its own speed `z` (so `dv`, mph over the hitter's usual, after what lateness, reaching and two strikes take off); the place along the bat `zA`; the bat's direction.
- **Missed** when `|off|` is past `reach`, and `reach` shrinks with the timing error squared times `late = exp(SWING.push.late x push)`: the harder the swing, the more a mistimed one misses. Bat speed enters a miss nowhere else.
- **Foul** two ways: *glanced* (a draw whose chance rises with how far off center the ball is met, `hit.keep`; it reads nothing else: not bat speed, direction, depth or launch), or *by the lines* (the ball's direction, in `B3.ball`).
- **Exit speed** = the most the swing can give (with `SWING.hard` holding back a swing past +2.1 mph) less three losses: off center, along the bat (hands and tip), a topped ball's slip. A glanced foul keeps the collision's bare speed.

## 2. What is wrong, as MLB measures it (all *measured*)
**A. Who misses, who fouls, who puts it fair (752a).** At the same pitch (3-inch grid, full count), per mph of bat speed over the hitter's own mean, points of 100 swings:

| | MLB missed, foul, fair | Ours |
|---|---|---|
| Fastballs | +1.27, -2.30, +1.03 | +1.95, -1.36, -.58 |
| Breaking | +.28, -1.21, +.92 | -.15, +.05, +.10 |
| Off-speed | +1.01, -1.60, +.59 | -.09, +.07, +.02 |

Among touched balls at the same depth MLB's fair share rises 1.45 points a mph, ours .04. Our fastball miss line crosses MLB's at the mean and is off by 6 to 9 points at each end; `push` is taken after a late swing is slowed, so lateness forgives itself. Our hitters slow for the wrong chase pitches (above the zone -2.8 mph for our -1.1; below it -.05 for -1.4).
**B. What a foul is (752a, 750a, 737c).** MLB's fouls are three-quarters poorly squared (25 of 100 reach .8 of the swing's most; ours 46). With the bat pointing near the middle MLB's foul is soft (median 74 mph); ours 81 to 83. Hard balls in the air go foul by the bat's direction in MLB (under 1 of 100 in the middle directions); our glance sends 21 of 100 foul in every direction and adds 8.2 hard fouls a game. Our fouls by the lines already match MLB's hard fouls (3.36 a game for 3.41).
**C. How hard, under the ceiling (750a, 752a).** The ceiling agrees (90th percentile of exit speed by bat speed within 1 mph; `SWING.hard` stays). Below it ours is hot: the median 3.5 to 4.6 mph over MLB's just under the hitter's mean; squared-up share of all contact 57.6 for 45.9. On fair balls alone ours is right to 32 degrees of launch and hot above (40 to 50: +2.3 mph, a fifth too many). Put the glanced hard flies back and we would have 8.4 fair balls a game hit 95 up at 25 degrees up for MLB's 5.4.
**D. Where it is met (749a, 750a, 752a, 604a).** Inside pitches met 12 inches deeper than their best lose 24.0 points of hard share in MLB, 10.1 in ours; under 10 degrees of launch ours GAINS. MLB's bat gains .39 mph an inch out front on inside pitches, ours .21; with our misses put back our bat is flat far out where MLB's still gains about .66. Our place along the bat scatters 8.2 to 8.5 inches in a band, half of it a free draw; the tip's loss reaches back through that draw. The jam's price on paper (604a) fitted the mean and made hitters more alike (spread 1.82 for MLB's 2.32).
**E. Direction, recorded only.** At a held bat direction our hard high flies go 5 degrees more to the opposite field (750a). This belongs to the bat's direction goal (7b2g1: working bat m9, third try unopened, 734a) and to outside question 36. **Nothing in this plan touches direction.**

## 3. The causes I think these are (each a *hypothesis* until the sandbox has tested it)
- **H1, one missing tie.** In MLB a hitter's slower-than-usual swing at the same pitch is a poorer swing: it meets the ball farther off center. In ours the swing's speed and its "where" error are drawn apart. A tie between them (the spread of `off` wider on a slower swing, narrower on a faster one, the whole spread kept) would by itself turn fouls into fair balls with bat speed (A), cool the middle and bottom of exit speed while leaving the ceiling (C), and raise the share of poorly squared fouls (B).
- **H2, the hard swing's misses.** `push` should read the swing's own effort, not the speed left after lateness has slowed it; it needs a floor; and slow pitches need a price of their own (today near nothing). MLB's +1.27, +.28, +1.01 are the targets.
- **H3, the glance's curve.** A ball met near the center almost never goes back (MLB's hard air balls); one far off center nearly always. Ours is too flat across that. Steepened alone it unhides too many hard flies (C), so it can only go in WITH H1.
- **H4, a glanced foul's speed** should pay the same losses as a ball in play. Nothing in play reads it (only the squared-up figure), so it is a fix of a written number, not of the game.
- **H5, the chase's slowing by direction:** up and away slow the bat; down and in hardly.
- **H6, the arc and the ridge (D):** the bat still gaining out front; the best depth by pitch side; the free draw along the bat cut down; the tip as a fall past the bat's end. H6 is read only after H1 to H3 are in, because who touches the ball changes every depth row (752a: our far-out bat looked slow only because the fast swings there missed).
- **What I expect to be wrong about:** H1 may not be one tie (MLB's slow swings may be late-decided swings, a tie to timing as well); H3's steepening may still leave too many hard flies (then the off-center loss is too small, not the glance too flat).

## 4. Two goals, named now, and their tries (charter 5.11 R2: a goal can't be renamed or split later)
- **Goal T, "the swing's three outcomes":** of 100 swings, missed, foul, fair by bat speed over the hitter's mean and pitch kind; the foul's make-up. Causes H1 to H5. New: **no try spent.**
- **Goal J, "hard contact by where it is met" (7b2g2, the jam):** hard share and exit speed by depth, pitch side and launch; the bat's speed by depth; hitters' spread in exit speed. Cause H6. Papers only so far (596, 601, 604; no sheet, no build): **no try spent.** Its paper gate (exit speed's fit 1.8) stays among its gates.
- **Not goals here:** direction (7b2g1); the flight (question 36).

## 5. The steps, in order
1. **7b2g12, the contact sandbox (paper; no `js/`; runs as "the one measure" beside the fielding builds).** Our recorded swings (every swing, 752's recorder, plus the draws it lacks: `z`, `off`, `zA`) replayed offline through a port of `place`, the glance, `collide` and the losses that gives back every recorded ball to .001 mph. Then H1 to H5 as switches on that port, each alone and together, fitted on MLB 2024 and 2025 and scored on 2026: the three target tables (`r24-q752/turn`, `r24-q752/fouls`, `r24-q750/dirarc`), exit speed's 25th, 50th, 75th, 90th by bat-speed step, hard balls in the air a game by launch, the fouls' speeds. It must say, with numbers: which hypotheses hold; whether ONE setting reaches every gate of goal T at once (charter's reach check); what it moves that it shouldn't (guards: the ceiling; misses, fouls, fair of 100 swings overall and by pitch kind and count; balls in play a game; strikeouts and walks per plate appearance on the sandbox's own counts).
2. **T's gates are then fixed by ruling, before any build,** from the sandbox's rows, each shown to be one that MLB's own three years pass against each other (owner's rule: a test real seasons pass most of the time).
3. **Goal T's builds, small, each with a sheet, a build and a judged play on fresh seasons** (703 to 706 are held for the errors' build; T starts at 707). The order the sandbox is expected to confirm: (T1) the hard swing's misses, H2, with H5; (T2) the tie and the glance's curve together, H1 + H3, with H4 riding along: never one side of that pair alone. If the sandbox shows T1 and T2 can't be judged apart (each alone makes a gated row worse), they are ONE build with one sheet.
4. **7b2g13, the depth paper for goal J,** on the sandbox with T's setting in: the arc, the ridge by pitch side, the draw along the bat, the tip; hitters' spread as a gate beside the fit. Then J's sheet and build.
5. **Read again after T and J:** hard fair flies from 32 degrees up (C) and the opposite-field drift (E), with answer 36 if it has come.

## 6. What no step here may touch
`SWING.hard` (750a); `speedCost`, `barrelCost` and `pathPull`'s halving (owner's choices); the bat's direction words (`SWING.bat`, `SWING.dir`, `steer`); the timing draw and `TIMING.off` (m9); Contact's tie to power (owner: never tied harder). All new words are levers, null by default, under `SWING`.

## 7. Left for R2.5 or the owner
Hitters' own usual contact point (MLB SD 3.2 inches, ours .6) and any split of Contact (owner's choice 673c); what bat speed is worth; checked swings (MLB's 25.4 missed of 100 includes them, 24.3 without; ours plays none: the owner's, small); foul tips (MLB 3.0 a game, ours none, counted as misses on both).

## 8. Cost, plainly
One sandbox packet and a ruling; then for T two or three packets a build (sheet, build, judged read), so 3 to 6; for J a paper and 3 more. About 8 to 11 packets in all, behind the errors' judged play, the throw home and the first look, with the sandbox and papers running beside them. The other choice, recording A to D as known misses, would leave bat speed worth the wrong things when R2.5 prices ratings: not recommended.
