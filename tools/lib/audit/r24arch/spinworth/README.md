The architect's check of Spin's worth (`state.md` 420). MLB: `node mlb.js DIR/m2.json CACHE_V2`, `node mlb.js DIR/m3.json CACHE_V3`; Savant's spin-direction boards `sd_YEAR.csv` (as `r24m/fork.md`) in `DIR/../spin/`.
Engine: a copy of the repo + `r24a/candidate.patch` (+ `spinplay.patch` for V3 and V4, with `T.MOVE.spinPlay = L.spinPlay` added to `tweak.js`), seasons by `r24a/season.js` into `DIR/out/POINT-SEED.json`. Read: `python3 -I read.py DIR H E V1 V2 V3 V4`.
Points (what differs from the packet's E): V1 mIn.FF 0, f .2, play.FF .08; V2 the same, f .4; V3 f 0 + spinPlay.FF .03; V4 f .2 + spinPlay.FF .02. H is the head. H, E, V1, V2 on 104-106; V3, V4 on 104-105.

`sys.js` (state 423): the build`s own shift of each type`s mean break, from the formulas, no luck: `node sys.js HEAD_ROOT BUILD_ROOT DIR/out SEEDS` (DIR/out/H-SEED.json from `season.js` on the head); then ids shared by two leagues.

`spinride.patch` (state 430; on top of `r24a2/build.patch`): the four-seamer's own spin draw moves the ball. Seasons with `r24a2/season.js` (its `tweak.js` also taking `spinRide`), salted by seed, 104, 106, 113, 115, 117, 119: N as built, R `spinRide.FF` .25 with `spinPlay.FF` .011. Read: `read2.py` (its paths are the scratch folder's) -> `out/spinride.txt`.
