# Step 7b2f6c: the door for the infield's third pass (paper and a scratch copy; nothing in `js/`)

**For:** the infield session (`claude/r24-07b2f6`). **Report:** `state.md` section 574. **Based on:** docs version 524; arm g4; 567, 567a, 567b, 573, 573a.

## Why
The infield's reach gate has missed twice (7b2f's build; then the hop, 563 and 565: g4 reads 5.9 on 2024-25 inside one draw's luck and **8.3 on 2026**). By charter 5.11 R2 a third build starts only after one paper has (1) written down, for both misses, what missed, by how much and why, each claim *measured* or *guess*; and (2) shown in a scratch copy one point that meets every gate at once. This is that paper. **If no point does, say so: door C is a good answer.**

## The one goal
One arm, built only from parts that MLB's plays size, that meets every gate of `judge.py` with reach read on ten jitters without the pitcher's and catcher's balls (gate 6), **on 2024-25 and on 2026 both**, or the plain statement that none exists and which gate stops it.

## The parts (each alone first, then together; tell your numbers first in `plan.md`, pushed)
1. **The wait on soft flat balls** (567's `keep`): chops left out of it (launch under -30 take the first point as today). Size from MLB's seconds to spare (573: .65 to .83 at the middle), not from the place met.
2. **A running cost by direction** in place of the flat .0165 s a foot: coming in, toward first, toward third, going back. **Size on 2024-25's outs by feet run and seconds left (573 part 3's table, all its cells); 2026 judges it and is never used to size.** Say how wide each number is held. If the plays can't hold a number within a factor of two, say so and leave that way as today.
3. **Who takes a chop.** Our catcher takes none (MLB 6.7 of 100 at 50 to 65 mph) and our pitcher 27 (MLB 45). Read from MLB's plays where the catcher and the pitcher have chops (feet from home, side, speed, launch: whole spreads), then the smallest rule that gives those shares. Read hits on chops with it: **does 15 of 100 move toward MLB's 22, and at which speeds?** This is the untested candidate for 573's open cause.
4. **The third baseman toward the hole** (+12 to +16 of 100 too many with 1.0 to 1.6 s) and **the shortstop's throw from the hole** (-4.1 hits of 100): does part 2 mend either? If not, what MLB's plays say is different there (where he starts by the batter's hand; the throw's length and the turn).
5. **2026's reach** (8.3): which cells carry it that 2024-25's don't? A year's shift in where infielders stand, or ours?

## Rules
- No gate loosened or re-read. Reach as 567a rules it; both readings printed.
- **Don't size a number by the row that judges it.** Each part's number comes from the table named above; `judge.py`'s gates only judge.
- Percentiles beside every middle; *measured* or *guess* on every claim; survivors named (Savant's table lacks hard low hits; an untouched hit's point is worked out, not seen).
- Every pair that cancels today is read both ways with each part (early to the ball against slow to let it go; double plays and hits; the pitcher's chops against the infielders').
- First base is read, not chased. Montreal out.
- Nothing in `js/`; checksum `7aa3cff8` at the end. Commit and push often. Leave `docs/plan.md` and the map alone; merge nothing into the work branch; no pull request.

## Report (section 574)
The two misses written down; each part alone; the joint point and every gate on both sets of years; what it won't mend; faults that cancel; told and got; your defaults; what you aren't sure of; and one of: **the build named with every number and its source**, or **door C with the gate that stops it**, or **the one question that should go outside** (with the tables it needs). Message the architect in ten lines or fewer.
