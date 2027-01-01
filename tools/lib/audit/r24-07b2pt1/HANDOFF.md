# Hand-off from 7b2pt1 (726): the working ground ball and the working steal are in `js/`, behind levers, all off. Parts 1 to 5 done; PART 6 NOT DONE (no season played)
1. **The scratch chains are retired for these two arms** (c49, p684, r684c). Arms: `arms/t16f.json`, `e4.json`, `joined.json` (`e4`'s keys, then `t16f`'s on top; `BALL.two.pick.at.P[0]` .823), `joinedn.json` (its null copy, `BALL.nil`).
2. **Play an arm from the repository:** `LEVERS="$(cat arms/joined.json)" B3_TWEAK=tools/lib/audit/r24arch/tweak.js node tools/gametest.js 1000 7` (or `tools/audit.js engine-cache ..`). **Trap:** without `B3_TWEAK` the levers are silently ignored and today's game plays. `sh sum.sh off t16f e4 joined` prints the checksums: `7aa3cff8`, `d367397a`, `d86d3bda`, `6f906e00`.
3. **A copy with the recorders, for measuring:** `sh reccopy.sh /root/w/rpt` (the repository's `js/` plus `recorders.patch`: both chains' recorders, no lever, no draw), then `COPY=/root/w/rpt sh sum.sh off t16f e4 joined`: the same four, shown Jan 1. If `js/core/ball.js` or `pitch.js` changes near a recorder the patch stops with an error: mend the patch.
4. `copies.sh` rebuilds the old copies from nothing (two minutes), only to check this port.

## Not done: part 6 (the four arms on 631 to 634, read together)
- **Play** on `/root/w/rpt`: the ground ball's as `../r24-07b2f50/play50.sh` does (`rec48.js`), the steal's as `../r24-07b2u8/play670.sh` (`rec670.js`, takes the copy as its second word). `play50.sh` has `/root/w/c49` written in it: run a copy of it with `C=/root/w/rpt`. Two recorders, so two plays of each season unless they are joined.
- **Read (a)** `../r24-07b2f50/read50.py` with `SEEDS="631 632 633 634"`; **(b)** `../r24-07b2u17/read684.py ARM 631 632 633 634`. MLB's side: `../r24-07b2f49/HANDOFF.md` 2 and `../r24-07b2u12/HANDOFF.md` 2.
- **Traps:** `read50.py` and `read684.sh` write into their OWN folders' `out/`: run copies of them. `read684.sh` has seasons 675 to 682 written in it.
- Neither reader has been run here: that they take `joined` as it is isn't shown.
