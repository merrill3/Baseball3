# Step 7b2g10: the bat ahead of square, measured; the lag and the sliding ball tried. Told and got (report: `state.md` 655)
Paper only. No seasons, no candidate, nothing in `js/`.

**The data.** The OpenBiomechanics Project, Driveline Baseball (`github.com/drivelineresearch/openbiomechanics`, commit `331af0d1`, release `dataset-v1`), CC BY-NC-SA 4.0 with its one more exclusion (nobody employed by, tied to or a large shareholder of a professional sports organization or a financial analysis firm). `LICENSE-DATA.md` read whole first: it says what the brief says. The data stays outside the repository (`/root/obp`); only scripts and small tables of many hitters together are here.
**How it was got.** Its downloader was refused (it wants a signed-in `gh`; the GitHub API answers 403 for this repository here). The repository itself was read by plain `git clone` of a public repository, which this session's own tool offered. The release's files answered an ordinary public link with no sign-in: `hitting_c3d.zip`, `hitting_joint_angles.zip`, `hitting_landmarks.zip`; all three match the project's own checksums.

**Seen before anything was told:** the repository's documents (pitching machine, about 65 mph from about 40 ft; 677 swings, 98 hitters: 517 college, 83 high school, 47 minor league, 30 independent; exit speed's middle 91), the marker files' layout, the first row of its tables. No lead, no bat angle.
**Why the raw markers:** the finished tables pass everything through a 20 per second smoothing, which mixes the frames after contact into it, and hold no bat axis. The point-of-interest table is used as a check on speed and climb.

## Told before part 1 is read (Dec 29, 2026)
**The reader.** On a made-up rigid bat with a planted lead, with markers' noise of 1 mm and a jolt at contact: the lead back within .3 degrees on average, 1 a swing (8 in 10). 🚩 **A trap named first:** the markers sit on the bat's skin, so the line through them can be 1 to 3 degrees off the bat's own middle line. It turns with the bat's roll, so it blurs between hitters more than it shifts the average (7 in 10); read with the markers' own skin fit out, and without, beside each other.
1. The lead's mean +1 to +5 (7 in 10), its sd 3 to 5; between hitters larger than within one (7 in 10). Along the bat +1 to +6 mph.
2. It grows inside and shrinks out front (6 in 10): 0 to -2 for 10 in more in front, +1 to +4 a foot inside.
3. It hardly moves with bat speed, under 1.5 degrees for 10 mph (6 in 10).
4. Frame by frame it falls into contact, by .2 to .8 degrees a thousandth (5 in 10): the hands slow and curl in.
5. The bat's own angle against the plane of the last 40 thousandths: within 2 degrees on average, sd 2 to 4 (6 in 10).
6. Climb rises .5 to 1.2 degrees a thousandth into contact, pointing turns 1.5 to 2.2 to the pull side (8 in 10).
**Part 2.** Bat speed's middle 66 to 70 on the sweet spot, 3 to 5 under MLB's; climb within 3 of MLB's; hang 28 to 34 (7 in 10).

**Found while building the reader (before the lead):** the files' frames aren't evenly spaced. Their times are 360 a second **rounded to whole thousandths** (3, 3, 3, 2 ...), so speeds taken from evenly spaced frames jump by a third every fourth or fifth frame. Each swing's own start is found; the barrel's speed is then smooth to .5 mph. The table's contact frame and the jolt agree within a frame in 530 of 607 swings.
**Got, the reader:** a planted -3, 0, 3, 9 read back as -3.04, -.04, 2.97, 8.97, sd .42 (held). *A first, stiffer curve read .75 too low; mended before any real swing was read.*
**Got, part 1's middle (first look):** 🚩 **the lead is about -5 to -6, not +1 to +5: the tip trails its travel, the bat moves about 6 mph toward the KNOB** (missed, wrong sign; the architect's "under 4" holds only as a number). Sd 2.5 to 3 (just under what was told). It grows by .4 a thousandth into contact (told: falls). The barrel lies 7 degrees above its sweet spot's 40-thousandths plane (told: within 2; missed). Climb +1.2 a thousandth, pointing +1.9 (held).

## Told before the checks, the splits and HitTrax's directions are read (Dec 29, 2026)
1. **The hands say the same:** the finger markers move toward the knob by 3 to 9 mph along the bat at contact (8 in 10). Other fits (30 thousandths degree 4; 35 degree 5; the plain step between the last two frames) within 1 degree (8 in 10).
2. **Splits:** further in front the lead is larger (less negative) or flat, 0 to +2 for 10 in; inside, larger, 0 to +3 a foot (5 in 10 each: my first guesses rested on the wrong sign). Bat speed under 1.5 a 10 mph (6 in 10). Between hitters more than within (6 in 10). Level under 1.5 apart (7 in 10).
3. **HitTrax's own directions** (604 of these balls: launch, bearing, pitch speed and fall). *Beyond the brief's list, added because it is the only place where the true bat and the ball's direction are on the same swing.* The collision with the **measured** axis in, the place solved from launch: r .75 to .9 (6 in 10); the middle left over, the part alike for both hands, -3 to +5, so no 13 to 15 (6 in 10). With a square bat in the plane instead: the leftover is 5 to 9 lower, so negative (5 in 10).
4. **What a lag would make:** at a lag of T thousandths the tracker's bat, read as square, needs a made-up lead of about -8.5 + 3 T round the vertical: 9 to 11 needs 6 to 7 thousandths, and the climb would then be 7 to 8 degrees too low (arithmetic from the first look, not a guess).
**Got** (`out/part1.txt`, `out/ball10.txt`):
1. Held: knob -6.2, lower hand -8.4, upper hand -5.8 mph; other fits -5.0 to -5.6 (the last plain step, 1.5 thousandths early, -6.3, as the rate says). All 84 hitters under 0.
2. Front +1.4 for 10 in (held); inside -.4 a foot as first cut, **with both hands' sides on two different middles, a fault of mine: the room's middle is 10 in off**; mended in `ball10.py`: about -1.9 (told 0 to +3: missed). Bat speed +1.3 a 10 mph (held). Between 1.7, within 1.8 (missed, equal). Level: all within 1.5 but the 4 independent-league hitters (-3.2) (held, just).
3. r .926 (told .75 to .9: missed, better); middle left over +3.8 (.9) (held); square bat -4.4, 8 lower (held).

## Told before anything of MLB's is read here (Dec 29, 2026)
**Already known:** 647's and 651b's MLB numbers; Driveline's squarest balls leave 2.4 (.8) above a square hit's launch **on the measured bat, where there is no lag at all** (middle +2.0).
1. **The architect's test comes back:** +2.1 +1.2 +1.8 within .5 (7 in 10). Since real, unlagged bats give +2.4, the climb's lag is about zero: -1 to +1 thousandths (6 in 10). By climb it rises, by tilt hardly.
2. **Direction** (squarest balls and all fair): MLB's ball less where the tracker points: +8 to +16 on the squarest (6 in 10), where Driveline's leaves about 0. Read as a lag alone 4 to 8 thousandths: so **no one lag fits both** (7 in 10).
3. **At one depth and speed** the tracker's pointing is well under Driveline's, by 5 to 15, its climb by 0 to 6 (5 in 10). The depth is each body's middle in both, so 2 to 4 inches of doubt.
4. **Speed kept along the bat, read on Driveline** (the measured bat; not on the brief's list): direction asks for less than .714, .3 to .6 (5 in 10; I have seen that the ball turns only .74 of what .714 gives).
5. **Part 4:** .60 throughout gives a fast less slow of +2.4 to +3.1; rising to .85 to .95 past 40 degrees +3.5 to +4.8 (6 in 10). Balls over by 5, square: 3.2 at .714; .60 2.4 to 3.0; rising 3.8 to 4.8.
6. **Part 5:** with the measured lead (-5.3 in the plane) the balls out of reach go UP, from 7.4 to 10 to 14 (7 in 10); with the measured barrel 6 to 7 flatter they come down again, to 2 to 5 (6 in 10); the rising share takes 1 to 2 more off. Direction then wants a middle of +20 to +27.

**Got, parts 3 to 5** (`out/lag10.txt`, `base10.txt`, `slide10.txt`, `put10.txt`):
1. The architect's +2.1 +1.2 +1.8 did **not** come back within .5: +4.5 +3.9 +4.3 on the same balls (n 5,539 5,789 5,775; launch less climb the same to a degree). The difference is what "a square hit's launch" is: ours counts the pitch's spin, which lowers it by about 2. With the spin out, on the squarest fifth: MLB +4.0 +3.6 +4.0, Driveline's unlagged +.8 (.8). *`base10.py` was written after `lag10`'s result was seen.* **The climb's lag: 1.7 to 1.9 thousandths, error .5; .3 to 1.6 with spin in, by what the machine's spin is taken as.** Told -1 to +1: missed.
2. Direction: ball less pointing on the squarest +10.0 to +10.2 (held). As a lag 5.0 (.4) thousandths. **No one lag fits both** (held).
3. At one depth MLB's pointing is 25 under Driveline's (told 5 to 15: missed) and its climb 10 to 13 under (told 0 to 6: missed); the two depths' zeros aren't known to be the same.
4. The share kept, by Driveline's direction: .15 to .45, tightest at .30 (held, the low side).
5. Fast less slow, .60: +3.9 (told 2.4 to 3.1: missed; my .714 gives +4.4 on these balls where 647 had +3.4); rising +4.7 (held). Over by 5: .60 2.9, rising 3.6 (held; just under).
6. The measured lead alone puts 12.5 out of reach (held); with the measured flatness 5.6 (told 2 to 5: missed); **sliding makes it worse, 12.2, not better (missed, wrong way)**: on a swing that points the other way the pitch's speed along the bat pulls the ball DOWN. Middle +25 (held).

## Told before one last follow-up (`off10.py`, made because of what `put10` showed, Dec 29, 2026)
*Seen:* moving the tracker's pointing to the pull side lifts direction's fit by 60 per 1,000 with a square bat, twice 647's lead, and takes the balls out of reach to under 1. I moved it too far (a degree of pointing is worth 1.6 of the ball's direction). *So:* a run of offsets, the size picked on odd game-days and judged on even ones, a middle left free each time.
1. Direction picks 10 to 16 with a square bat, 8 to 14 with the measured bat (6 in 10); the gain on even days +50 to +70 per 1,000 (7 in 10).
2. At the picked size the middle left is within 4 of what Driveline's own balls leave (-4.4 square, +3.8 measured) (6 in 10). *This is the test that could fail: the middle isn't used to pick.*
3. Balls out of reach at it: under 1.0, errors alone .2 to .5 (7 in 10). The two hangs (high balls; direction) then within 6 (4 in 10).
4. Each year picks within 3 of the others (8 in 10).
**Got, the follow-up** (`out/off10.txt`): 1. missed: direction picks 4 to 8 (square) and about 0 (measured bat), for a gain of nothing on even days. **What I had seen (+60 per 1,000) was made by scoring each form on its own set of balls; on one set it is gone** (`put10.py` mended and run again). 2. missed (middle left +3 to +8 square, +22 measured). 3. missed (3.3 and 4.2 out of reach at the picked size). 4. missed by a little (4.3 7.7 5.2). *So a constant fault in the tracker's pointing isn't shown by direction's shape.*
Two more mends after first runs, neither moving a headline: the lead's slope by side (both hands put on the room's true middle), and the high balls' ask (the first crossing, not the last).
