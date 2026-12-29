# Hand-off for 7b2r8: play 585 to 590 once and read them once (Dec 29, 2026)
**Nothing of 585 to 590 has been played.** The first session stopped here on the architect's word, because its context was too full (about 317,000 tokens, past the brief's 250,000). It wrote and tested everything below on old seeds. The told note is `plan.md`: every gate, what each count holds on both sides, the told ranges. **It is pushed and closed: change nothing in it, in the arms or in the reader's gates.** Don't rerun the told ranges.

## From nothing to the read (nothing under `/root/w` survives the machine)
```
R=$(git rev-parse --show-toplevel); A=$R/tools/lib/audit; V=/root/w/c614v; mkdir -p /root/w /root/w9
# 1. The arms' checksums, gametest 1000 7: hbfw 8044a012 (seed 8 dc3a3d83); hbfw0 57eb634e (c458f28c); h8 51818263; lever off 7aa3cff8 (7bb6f478)
cd $R; LEVERS="$(cat $A/r24-07b2r8/arms/hbfw.json)" B3_TWEAK=$A/r24arch/tweak.js node tools/gametest.js 1000 7
# 2. The copy the seasons are played on: js/ with the recorders' hooks and the glove counter (no draw, no play moved)
cd $A; sh r24-07b2r5/copy75.sh $V; python3 -I r24-07b2q/build98.py $V; python3 -I r24-07b2r8/past614.py $V
for f in r24-07b2q/rec623.js r24-07b2o/rec637.js r24-07b2r8/rec614.js; do mkdir -p $V/tools/lib/audit/$(dirname $f); cp $f $V/tools/lib/audit/$f; done
ln -sfn $V /root/w/copy623; node r24-07b2f2-turn/parks.js $V > /root/w/outparks      # must print [14,29]
#    in $V, the first line of step 1 again: 8044a012
# 3. MLB: Savant's balls in play (59 files, a minute or two) and sprint speeds
sh r24-07b2f/fetch.sh bip
for y in 2024 2025 2026; do curl -sL -A Mozilla/5.0 -o /root/w/sprint-$y.csv "https://baseballsavant.mlb.com/leaderboard/sprint_speed?min_season=$y&max_season=$y&position=&team=&min=0&csv=true"; done
python3 -I -W ignore r24-07b2r/mlb.py      # /root/w9/m.pkl: 373726 balls, 225323 runners, 4 without a name
# 4. PROOF ON AN OLD SEED before the verdict: 647's .run .hit .gb must be the lines of r24-07b2q7/out/hashes.txt (sha256, first 16 letters)
cd r24-07b2r8; sh play614.sh /root/w/rtest $V hbfw 647 648; python3 -W ignore read614.py /root/w/rtest hbfw - - 647 648 | head -45
# 5. THE VERDICT, once (18 seasons, four at once, about 12 minutes: run it in the background)
sh play614.sh /root/w/r614v $V "hbfw hbfw0 h8" 585 586 587 588 589 590
ls /root/w/r614v/*/ok | wc -l      # 18
cd /root/w/r614v; sha256sum *.run *.hit *.gb *.ev *.past */*.gz | cut -c1-16,65- > $A/r24-07b2r8/out/hashes.txt      # commit and push BEFORE step 6
# 6. The one read
cd $A/r24-07b2r8; python3 -W ignore read614.py /root/w/r614v hbfw hbfw0 h8 585 586 587 588 589 590 > out/read.txt
```

## The gates as ruled (the full table is in `plan.md`; `read614.py` prints pass or miss for each)
- **The clock's:** A1 to A5, B1 to B8, MLB's values to a tenth (649b: B2 on the ground out above 37.5, A5 center out above 51.9); outs of 100 tries first to third, on the ground under two out (2.2) and with two out (1.2), within two errors of the two together. **In the air under two out: READ** (the owner's choice, 648b).
- **The choice's:** first out at third 6.5 and 3.7, at home with the bases full 23.3, within 6 (649d); double plays 32.3 and 27.2 within 5, first alone 32.6 within 3; **a runner only 21.3 within 5 (649c), a miss told beforehand;** no throw home with .12 s or less; less `hbfw0` on the same seeds: hits with the bases full not above by two errors of the pair, infield hits within 3 of 1,000, errors within .01 a team-game.
- **Judged apart:** a miss of the choice's takes nothing from the clock's rows (649c). A miss is a miss; no row moves after the read.

## For the report (`state.md` section 614)
- The verdict first, every gate in one table; told beside got (`plan.md`); credit both sessions.
- Say plainly: 628's and 642's passes on "a runner only" (23.7) and on infield hits' level (69.0) were by unlike counts. The level of infield hits is written as a miss of the infield's (MLB 60.5, ours about 68.5), never as a pass.
- Not gated but printed for it: what each chance came to on both sides, infield hits by who had it and by speed, our balls by an infielder's glove (14.9 of 1,000 were singles an outfielder had on season 647; MLB 8.5), left field by depth, the runner's speed by fifths.
- Faults that cancel, seen on the twenty old seasons and to be looked for: infield hits by speed (too few at 60 to 70 mph, too many from 80 to 100) and by who had it (pitcher and catcher too few, the other four too many); tries by speed (slow runners go too seldom, fast ones too often); a runner only too many against the batter only and the choices with an error too few.
- MLB's "22 to 32 of 100 from slow to fast" (632) is first to third in the air under two out in three speed groups: under 27, 27 to 28.3, 28.3 ft/s up. The reader prints those and the fifths.

## Traps
- `play614.sh` never plays a season whose folder exists. If one fails, look at its `.log`; the same seed gives the same season.
- Don't change the copy while seasons play: each seed reads its `js/` afresh. Don't open any season file but by hash before the push.
- A loop that waits with `pgrep -f NAME` finds itself and never ends.
- `read614.py` takes about a minute for 12 seasons (tested with all three arms on 647 to 650); it needs BASE for three of the gates (without it they aren't counted: 37 gates instead of 40).
- MLB's play text holds players' names: print it nowhere that is committed.
