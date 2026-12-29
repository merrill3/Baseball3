# Hand-off from the census session (Dec 29, 2026)
Branch `claude/r24-07b2o`; reports 637, 637b. **Nothing under `/root` survives the machine.** The list below was run in this order, but not from nothing in one go.

## Fetch (nothing downloaded is committed)
- **The words:** `sh fetch.sh`: Savant's search, every pitch, 2024 to 2026, four days a file, 143 files and about 1.5 GB in `/root/w/all`. It keeps what is there and names what is missing: run it again until nothing is.
- **The codes:** Retrosheet's event files, from the public mirror `chadwickbureau/retrosheet`. Attach it for reading with the session's add-repository tool, then clone it. `retrosheet.org` and `statsapi.mlb.com` are refused by the network: leave them. Retrosheet asks for its notice wherever its data is used (it is in 637).

## Run order (Python with `-I -W ignore`)
1. `words.py` (pitches, one row a plate appearance), `extract.py` (`x.pkl`: words coded, each runner's end; `re.pkl`: the run table).
2. `retro.py MIRROR/seasons` (`retro.pkl`).
3. **The scratch copy:** `sh r24-07b2r5/copy75.sh COPY`, `r24-07b2q/build98.py COPY`, `r24-07b2r6/build632.py COPY`, then copy `rec637.js` into COPY's `tools/lib/audit/r24-07b2o/`. Prove it: `gametest.js 1000 7` with `hbf` gives `d6d13505`, with either hook.
4. `COPY=.. sh play637.sh /root/w/r637 hbf r24-07b2r7/arms/hbf.json 623 624 625 626` (and `off` with `none`).
5. `ours.py /root/w/r637/hbf-` (`o.pkl`).
6. Side by side: `kinds.py`, `retro_kinds.py`, `beside.py`, `three.py`, `shapes.py`, `phrases.py`, `eye.py`, `offwp.py`. Then `lfhome.py` (after `three.py`), `singles.py` and `behind.py`. Each writes to `out/`.

## Traps
- **Savant's words cover the last pitch only.** Steals, wild pitches and pickoffs before it are in the codes alone.
- **Names:** "Jr.", accents, "d'A..", a capital at the start of an event ("Throwing error"). `phrases_lib.py` deals with these; don't write a new stripper.
- **Never print a play's text into `out/`:** it holds real names. `eye.py` and `three.py` write them under `/root/w`. This branch's early commits do hold some; merge by squash.
- **Our log scores a throw elsewhere with all safe as a single**, not a fielder's choice.
- **"In the air" by the word isn't by the angle:** ours calls fewer balls liners than Savant. Use the angle (9.5 up) for a comparison.
- **Outs a season aren't outs of tries,** and second base taken or empty changes the answer (637b).
- `both.py` (632) drops the man on first when second is taken: read `singles.py` for him.
- `ours.py` overwrites `o.pkl`: `off` and `hbf` can't both be there.
- `rec637.js` needs its `kn` field for hits off a glove; an `.ev` file without it reads 0.
- "Strikeout and a runner out": ours prices the strikeout alone. Don't read that price.

**Seeds:** 623 to 626 played (`hbf`, `off`). 627 to 630 unopened. Never 585 to 590.
