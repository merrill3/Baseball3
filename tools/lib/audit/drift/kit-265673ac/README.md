# The pinned base kit for the engine 265673ac (R2.4 step 1b, `state.md` 458)

**The engine:** the head with the sweeper (R2.4b); `node tools/gametest.js 1000 7` checksum **265673ac**. **The base from it:** `../base-r24b.json`.
**The seeds:** 58-63 for the base, 64-69 for the reshuffle: the same as the kit before (`../kit-709832db/`, engine without the sweeper, base `../base-r24.json`, both kept), so the two kits compare seed by seed. **MLB's side:** `audit-cache-v2`.

## What is here
| Files | What |
|---|---|
| `bat-sS`, `pitch-sS` | the batter ladders (`--links=both`) and pitch ladders |
| `season-sS` | one season each, the league line |
| `ledger-s58-n3`, `ledger-sS-n1` | the run ledger: three seasons pooled (what the base compares), and one season a seed (its spread) |
| `league/mS`, `league/bS` | errors, earned share, steals; double plays, doubles, triples, strikeouts |
| `reshuffle/` | the same on seeds 64-66 and 67-69, and how much of the base a reshuffle alone would call moved (`reshuffle.txt`) |
| `self-check.txt` | the kit against its own base: 0 moves |

**Made by** `../kit.sh MLB_CACHE_V2 KIT_DIR` (about 45 minutes, four jobs at once; a stopped run goes on where it was), then `../pin.sh KIT_DIR BASE.json "NOTE"`. The rule is `base-r24.json`'s, unchanged: `pin.sh` on the old kit gives that file back byte for byte.

**How a packet uses it:** as `../kit-709832db/README.md` says, with `base-r24b.json` as the base. **Pass `--skip-time`:** this machine was about 1.6 times slower than the old kit's (seed 58 alone: 79 s on the old engine, 83 s on this one; the old kit says 50) and busy, so the season times here (up to 107 s) say nothing about the engine. Five season texts end in the 90-second cap for that reason; seed 58 played alone passes every check with the same numbers.
