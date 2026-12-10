# A3 · The reducer, the cache, and the report writer
Packet A3 · built 2026-12-10 · commit 15b0e8d · manifest sha256:9f9040673e57… · no seed · runtime 1 s (3 smoke days)

**Answer.** Done. `node tools/audit.js reduce RAW CACHE` turns raw Statcast days into monthly `pitches-YYYY-MM.tsv.gz` files and a `manifest.json`; `tools/lib/audit/cache.js` reads them back typed; `report.write` and `node tools/audit.js check` write and police every packet's outputs. The smoke days (2024-07-10, 2025-07-09, 2026-07-08; 13090 pitches) reduce from **683 bytes a pitch raw to 440 as TSV and 165 gzipped** (4.1× smaller). No gates in this packet.

| Key number | Smoke days (cache) | Reference | Note |
|---|---|---|---|
| heart share | 27.2 % | 27.6 % | real.attack, 12 days |
| shadowIn share | 22.8 % | 22.7 % | real.attack, 12 days |
| shadowOut share | 19.9 % | 19.9 % | real.attack, 12 days |
| chase share | 21.7 % | 21.8 % | real.attack, 12 days |
| waste share | 8.5 % | 8 % | real.attack, 12 days |
| four-seam VAA | -4.76° (sd 0.98, n 3904) | about −4.5 to −5° | approximate public figure, not checked here |
| four-seam IVB | 15.7 in (sd 2.91) | about 15–16 in | approximate public figure, not checked here |
| four-seam arm-side break | 7.14 in (sd 3.94) | about 6–8 in | approximate public figure; both hands positive |
| whiffs per swing | 24.7 % (n 6349) | about 24–25 % | approximate public figure, not checked here |

**The cache.** 77 columns: the 64 required pitch-level columns of A2 (numeric IDs and categorical codes; every name and free-text field dropped), then ivb, hb, vaa, haa, zone, count, swing, whiff, contact, foul, inplay, bunt, pc. The manifest holds rows, raw bytes and dropped rows per day, rows, bytes, SHA-256 and blanks per column per month file, each column's type, and the commit. Blank shares (all pitches): arm_angle 0.2 %, release_spin_rate 2.5 %, vaa 0.2 %, zone 0.2 %, bat_speed 52.4 % (blank on takes).

**Tests** (`tools/tests/audit.test.js`, on `tools/tests/fixtures/audit/`: 3 invented games over two days and an empty day, every ID made up): the rows come out sorted with the text fields dropped; IVB, arm-side break, VAA and HAA match a hand calculation; every attack zone and the blank one; pitch counts per pitcher and game, through a pitching change; the swing flags and count code; the manifest's rows per day (the empty day as 0), blanks and SHA-256; the reader's round trip; `check` passing a good output and refusing each kind of bad one.

**What it changes in Phase 2.** Nothing directly: every later packet reads this cache through `cache.each` and writes through `report.write`.

**Claude's defaults (A3).**
- Arm-side break is positive on the arm side for both hands: −12 × pfx_x for right-handers, +12 × pfx_x for left-handers (Savant's pfx_x is the catcher's view; this matches Savant's `api_break_x_arm`). The packet's "mirrored for left-handers" read as "arm side positive".
- VAA and HAA at the front of the plate (y = 17/12 ft) from the fit at y = 50 ft: vy_f = −√(vy0² − 2·ay·(50 − 17/12)), t = (vy_f − vy0)/ay, VAA = −atan(vz_f/vy_f), HAA = −atan(vx_f/vy_f), in degrees; HAA in the catcher's view (positive toward first base), not mirrored by hand.
- The swing flags keep attackOnly's description rules (swing: swinging_strike, foul or hit_into_play; whiff: swinging_strike or foul_tip), plus foul (any foul but the tip), contact (a swing but not a whiff), inplay and bunt (any bunt description; attackOnly drops those). Zones are stored for every located pitch, bunts included; readers drop bunts as attackOnly does.
- Raw values are stored as Savant writes them (no rounding); derived ones rounded (breaks 0.01 in, angles 0.001°). Rows with another game type or no game, at-bat or pitch number are dropped and counted. The categorical codes (pitch type, description, events, bb_type, home team, hands, half-inning) are kept; they are codes, not names.
- `pc` counts the pitcher's pitches in the game before this one, in sorted order, carried across months within one run (a game resumed the next month keeps counting). The count code is "balls-strikes".
- `check`'s rules where the plan leaves room: keys named like name, player or mlbam are refused; any array over 100 items is refused; a gate needs an id, a rule and a verdict of pass, fail or inconclusive; an estimate (an object with r, sb, b, mean, lift, r2, value or p) needs n of its own, an enclosing object's, or its population's (through `pop`).

**Caveats.**
- The plan's example JSON (section 8.1) gives a gate and a ladder target no n; under the rule "every estimate has n" they need one (an `n` or a `pop`), so later packets should add it.
- The smoke days are one day a season; A4's full reduce is the real test of memory and time (a month is held in memory as joined lines, about 130,000 rows).
- `pc` relies on Savant listing every pitch; a pitch missing from the file would undercount the rest of that pitcher's game. It carries across months only within one `reduce` run, so reduce a season in one run.
- Size: the four library files are 295 lines; `tools/audit.js` grew by about 120, most of it this brief's text. That is past the packets' "about 300 lines" budget by the brief's prose, not by logic.
- This packet's branch starts from A2's (`claude/wizardly-babbage-knxvu4`), which lacks main's later docs-only commit (backlog item 9, docs version 227); nothing here touches those docs.
- The smoke files and the cache lived in this session's scratch folder (gone when the session ends); A4 builds the real cache.

**Reproduce.**
```
RAW=/some/scratch/folder; CACHE=/another/folder   # both outside the repo
node tools/audit.js urls --set=smoke --dir=$RAW | grep '/sc_' | while IFS=$'\t' read f u; do
  [ -s "$f" ] || { curl -s -A Mozilla/5.0 -o "$f" "$u"; sleep 3; }; done
node tools/audit.js reduce $RAW $CACHE --report
node tools/audit.js check
node tools/test.js audit
```
