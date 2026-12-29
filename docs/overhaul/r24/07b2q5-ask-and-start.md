# Step 7b2q5: what the infielder asks, and where the runner starts (paper; a scratch copy only if part 4 is reached; nothing in `js/`)

**For:** the 7b2q4 session (`claude/r24-07b2q4`; keep the branch). **Report:** `state.md` section 640 (two hashes). **Based on:** docs version 592; 639, 639a; 623 and 628 (the reader that sized the infield's choice for forced runners).

## Why
639: with our runner going at MLB's rates, our infield throws at the man going home 39 times of 100 (MLB 28) and gets him 97 times of 100 (MLB 69); at the man going to third 27 (MLB 5.5). Two numbers are standing in for things nobody measured: the fielder's .12 s, and the runner's start (17 ft off third, breaking as the game has it).

## Tell first (pushed before each part is read; a script written after its result was seen is named as such).

## Parts
1. **The reader and its controls, before any row of MLB's is read by it.** 623's reader, for a man not forced: on each grounder, the seconds he has to spare at the base he goes for, from where and when the ball is had (Savant's infield files), the throw's length, and his own run. **Controls on our own plays (`hbfw`, and the arm `nearR` of 639, where he goes at a rate): the reader gives back the game's own ask (.12 s) and its own start; a planted difference in each (the ask by .2 s; the start by 8 ft) comes back within two errors, each alone and both together.** Noise as MLB's files have it (the 15 ft grid; his speed as a season's figure, not the play's) is put into ours before the control is read. **If a control fails: one named mend, then stop** and say what the reader lacks.
2. **MLB, by the reader, each year alone:** of 100 men who go, thrown at, by seconds to spare (whole curve); of 100 thrown at, put out, by seconds to spare (whole curve); at home and at third apart; the infield in and back apart; by who has the ball. **From the first curve: what the fielder asks. From the second: where its middle sits against ours, which is the runner's start (feet, or seconds of break), and how wide it is against ours (the race's spread).** *MLB's throws are only those the words name, so "thrown at" is a floor: say how much it could move the ask.*
3. **The man on second on a ball behind him** (MLB goes on 95 of 100, ours 66): by the same reader, what he has to spare in ours when he holds. Is it his start, his ask (.08 s), or his error? One of the three by name, with its size, or "not told apart".
4. **Only if parts 1 to 3 give the numbers with their controls met: the candidate again on the scratch copy.** The infield in by MLB's habit (639's table); **the man on third goes on contact by MLB's habit against the infield's depth (639's table: back 99 to 100; in, by outs and men on), and every other choice of his and the man on second's is by the race, with the start and the ask as read, never at a rate;** the fielder asks what part 2 read. `hbfw` beside it. **Build seeds 635 to 638; then read once on 639 to 642 (hashes pushed first).** The ten cells of 639 (held, up, out within 8 of 100: eight needed); outs on him a league-season by base (MLB 199 and 78); thrown at and put out of 100; first out at home on first and third (MLB 9.8 without bunts); hits of 100 low balls with the infield in and back (28.3 and 17.8); every gate of 628a, every A and B gate; double plays by state; wild pitches and passed balls a team-game beside .343 (the guard); runs as a check only.
5. **A sheet only if all are reached at once.** Otherwise: what is still missing, and the outside question as you would ask it.

## What the player sees (not yours to decide): as in 7b2q4's brief.

## What could cancel
The fielder's ask against the runner's start (a late runner and a careless fielder give the same outs as an early runner and a careful one: this is why both curves are read, and the control plants both); throws nobody wrote down against the ask; the infield in against back inside one curve; home against third; none out against one out.

## Rules
As 7b2q4's brief. Bunts out by Retrosheet's codes. An error over a few seasons is set beside the error over the plays, and the larger is used. Never play 585 to 590 or 627 to 630. If your context reaches 300,000 tokens before part 4, stop after the part you are in, bring `tools/lib/audit/r24-07b2q4/HANDOFF.md` up to date, and say so.

## Report (section 640)
The answer first: the two numbers, or which control failed. Then told and got; the curves (each year); ours beside; the candidate if played; decisions (Claude's defaults); what isn't verified. Message the architect in eight lines or fewer.
