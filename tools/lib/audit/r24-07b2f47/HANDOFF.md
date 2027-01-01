# Hand-off from 7b2f47 (716): `t15` (`76d687ef`) played once on 631 to 634. The report is `state.md` 716
1. **Copy, from nothing:** c40 as `../r24-07b2f40/HANDOFF.md`, then `sh copy47.sh /root/w/c40 /root/w/c47` (touches `ball.js` only). The chain is 13, 14 (both on c651), 15, 17, 18, 19, 20, 24, 26, 29, 30, 31, 33, 34, 36, 37, 38 (from `r24-07b2f38b`), 40, 47; about a minute. `arms/t15.json`, `t13`, `t14` to `/root/w/arms`; `off.json` is `{}`; `t14n` is `t14` with `"BALL.nil": true`; `echo 20 > /root/w/acc36.json`.
2. **MLB:** `mkdir -p /root/w/oaa /root/w/arms`, then as 7b2f40. The fetch script fails if `/root/w` isn't there.
3. **Play:** `sh play47.sh check ARM ..`, `sh play47.sh ARM ..` (two minutes an arm).
4. **Readers** (`python3 -I -W ignore`): `fit47.py` (the paper, from `t14`), `read47.py ARM ..`, `after47.py ARM`. Output in `out/`. Caches as 7b2f40's trap.

## Not done: a multiplier on each man's wild throw (the architect's word, after part 0). One round is left
- **Where it acts:** `E.throw` has one use that plays, in the infield's ground ball: `g.rng.chance(E.throw * fd.hands * throwD / 100 * (stop.dive ? E.hard : 1))`. It is the fielder's own first throw after the ground ball, to any base, by the throw's length and his Hands. It is skipped when he carries the ball, and when `FE` is set (the failed feed to second has its own shares, `BALL.two.err`). The other two uses (`B3.S37`, `B3.S40`) are recorders. The relay uses `ERR.adv`. No feed, relay, outfield or pickoff number comes from it.
- **Lever:** `* (E.throwBy && E.throwBy[fd.pos] || 1)` inside that chance: a new key, the form kept. Keep the recorders in step.
- **On paper (MLB's rate over `t14`'s, own throw, count (a)):** first 2.4, second .40, third 1.54, short 1.03, pitcher 1.96. Not fitted with errors or checked for balls that leave the glove's count.
- **Unlike the shares, it changes the field:** runners move, draws shift, so the seasons won't be the same balls. The null pair is needed.
- Glove shares stay as in `t15`.
- **Look first:** our chance is straight in the throw's length with one rate for all. Second's short throws are wild too often and third's long ones too seldom, so the form may be at fault, not the men. Read throws by length before five numbers are set.
