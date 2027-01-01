# Hand-off from 7b2f32 (701): the report is `state.md` 701; all three parts read
1. **Copy:** `c30` as `../r24-07b2f30/HANDOFF.md` (the chain `copy13 14 15 17 18 19 20 24 26 29 30`; after `copy13`, copy `../r24-07b2f1[0-3]` and `9b` into its `tools/lib/audit/`). Arms to `/root/w/arms`: `none.json` is `{}` (not `../r24-07b2r/arms/none.json`, which is another arm), `hbfw2`, `t7b`.
2. **Seasons:** `sh play32.sh check ARM ..`, `sh play32.sh none hbfw2 t7b` (631 to 634; rows `/root/w/s32/ARM-SEED.f32.b`, told at the top of `rec32.js`).
3. **MLB:** `../r24-07b2f16/fetch16.sh`'s ball lists only (59 files, about 15 minutes); no sprint pages, no tracked plays.
4. **Readers** (`python3 -I -W ignore`): `read32.py prep|a|b|c|d ARM ..`; after rows were seen `why32.py ARM ..`, `after32.py`. Output in `out/`.

**Trap:** our season files (`pitches-*.tsv.gz`) hold fouls with a speed and a launch; MLB's lists hold balls in play only. Keep rows that have an event.
**Trap:** `/root/w/m32.pkl` is a cache.
