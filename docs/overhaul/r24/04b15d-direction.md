# R2.4 step 4b15d: which way the ball goes, from MLB's own bats (the brief)

*Dec 25, 2026; the architect, session 3; Claude's default. It measures and plans; nothing goes into `js/`. Report 510.*

**The question:** does one direction rule, taken from where MLB's bats point at contact, bring `d0`'s homers, doubles, strikeouts and grounders back inside the gates?
**Starts from:** `tools/lib/audit/r24-04b15c/arms/d0.json`, `lever15c.py` on a copy of `g7`. **Read:** 509, 509a, 508 parts 5 and 8, 507c, 506's rule for direction. **Tools:** `r24arch/batdir.py`, `r24arch/out/batdir.txt`, `out/bytype.txt`, 4b15c's.

## Do (branch `claude/r24-04b15d-1`)
1. **Check 509a's table** with 2024 and 2026, and by exit speed (under 60, 60 to 85, 85 to 95, 95+), type and side of the plate. Remember `attack_direction` is below 0 toward the pull side for both sides. Fit *before the lines cut it*. Then the free test: the share kept fair by launch against MLB's fouls that have a launch angle.
2. **One rule:** where the bat points, from depth (1.28 degrees an inch, spread 7.0 besides); where the ball goes, from the bat's direction and launch less the bat's angle. It replaces `pullAt0`, `insidePull`, `evPull`, `evPullAt`, `sprayLA`, `sprayTop`, `sprayCap`, `sprayBase`, `sprayNoise` as far as it can. `pathPull` is an owner's choice (298): its effect must stay. Count numbers before and after.
3. **Fouls once:** the ball either crosses the line by direction or is fouled by 509's chance. 509's chance was fitted beside other directions, so the two may count the same foul twice. Refit the chance after the direction, by arithmetic.
4. **Expected numbers, then play** 901 to 904. Then, only if needed and in this order: the level of fouls, the infield (`hot`, `onRun`, spots), drag. One refit each.
5. **Then 905 to 908,** unseen by the arm.

**Gates:** 509 part 1's table, none looser, with 508's. **Of direction:** fair balls' 10/25/50/75/90th by launch (509's four bands under 0, and 0 to 10, 10 to 25, 25 to 40, 40 to 60) on average within 2.5 degrees of MLB; 95+ mph at 20 to 40 degrees pulled 15 or more 35 to 39 % (MLB 37.0); balls under 60 mph as 506 reads them. Whole spreads, not only averages.
**Stop and write to me early** if homers can't reach 1.104 with directions on MLB's, or if two gates can't both hold. Don't move direction off MLB's to mend a line.
**Not here:** swings by height (4b20b), launch by height for cutters and four-seamers, exit speed by type, game time.
**Seasons:** loose leagues 901 up. 353 to 400, 425 to 472 and 505 up stay unplayed. Never Montreal's park.
**The report** as before: verdict first, what failed, defaults, what isn't verified, the next prompt. No model names.
