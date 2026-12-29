# Hand-off from 7b2r7b (Dec 29, 2026)
Branch `claude/r24-07b2r7b`; reports 636, 636b. Read `../r24-07b2r7/HANDOFF.md` first: its rebuild list was run here from nothing, in one go, and all six checksums came back.

## What the older two lacked
- `/root/w/outparks` must exist before `both.py`, `count.py` or any gate.
- `r24-07b2f2b/fetch.sh` has no switch for its long `br` part: fetch `sprint-YEAR.csv` with its own first `curl` line.
- `lib623.py` reads the team list from `/root/w/copy623`: `ln -s COPY /root/w/copy623`.
- `gates.py` and `gb.py` have their folder written in. `gates636.py ARM ..` takes `DIR=` and `SEEDS=` and does A, B and the choice's gates against `hbf`.

## Here
| File | What |
|---|---|
| `copy636.sh COPY` | the scratch copy whole (`copy75`, `build98`, `build632`, `build636`) |
| `play636.sh DIR ARM ARM.json SEED ..` | seasons with `rec636.js`, `COPY=` set, `</dev/null` |
| `play636b.sh` | the same with `rec636b.js` (`.ldr`: the lead's exact chance of going) |
| `arms/` | `hbf`; `hbs` (`BALL.clock.trail` `{on: 'stop'}`); `hbr` (`{on: 'turn'}`) |
| `count.py`, `lead.py`, `where.py`, `one.py`, `mix.py` | the counts; each first line has its command |

**`.tag` rows** (26 wide, columns in `rec636.js`): every runner on base at a ball caught under two out, whoever caught it, the man on first and a runner doubled off among them. `play` is the same number as in `.run`. `m` is his real seconds to spare and is empty unless he was thrown at; `leadm` is the lead's, there only if he went. `past` 1: the throw went behind the lead. `over` 1: the lead's out ended the inning.

## Traps
- **Errors over four seasons can come out far too small.** Take the larger of the flies' and the seasons' (`count.py` does; `lead.py` doesn't, and that misled 636).
- On a tag-up the game always throws at the lead; the .4 s is a hit's rule, borrowed by `build636.py`.
- `on: 'cut'` in `build636.py` was never played or checked.
- `tagupAsk` gives the man on first the plate's word; `trailGoers` goes round it.
- The scratch rule's replay is rough and the box score doesn't name the runner behind.

**Seeds:** 623 to 626 played (`hbf`, `hbm`, `hbs`, `hbr`). 627 to 630 unopened. Never 585 to 590.
