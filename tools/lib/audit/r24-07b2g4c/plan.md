# 7b2g4c (report 734): plan, written before any new row was read. Paper and a bench, NO VERDICT, no arm, nothing in `js/`
**Arm:** `joined` (`6f906e00`), levers off `7aa3cff8`, on the repository and on the recorder copy (731's). Seasons 631 to 634 (spent), 731's recorder. MLB 2024 to 2026: 731's balls in play, and **every foul** (`fouls.sh`: Savant's search, `hfPR=foul`, 728's ten-day ranges; foul tips and bunts are other labels and stay out; one request at a time). Colorado's and our high parks out. Counts only.

## The strays as the code has them (`steer`, read whole)
Chance = logistic(-4.375 + .524 (topped turn / 20, 0 to 2) + 5.395 lost), lost 0 to .7: at most .48 unless topped far. Then anywhere: a bell at 12.44 to pull, 40.14 wide, on the field's own scale; no map, no left-hander's shift, no bat. Else the bell. Fouls come from both.

## The bench
731's `bench.js`, called, with its proof run again first. To carry fouls and a ceiling I ask the engine's own rule for two sets of draws a ball, **never redrawn**: all bell (`at` -99) and all stray (`at` 99), and mix them by the chance. A draw past 45 is a foul. **Second proof:** mixed with today's constants it must give 731's own redrawn bench on fair balls within .5 degree at every mark, and our own share fair.

## The form fitted: chance = top x logistic(at + turned t + lost x lost)
| Constant | Today | Range | Trades with |
|---|---|---|---|
| `at` (where it starts) | -4.375 | -14 to -1 | `lost` (strongly), `top` |
| `lost` (how fast it rises) | 5.395 | 2 to 30 | `at` |
| `turned` | .524 | 0 to 2 | `lost` (topped balls lose more) |
| `top` (ceiling; today none) | 1 | .2 to 1 | `at`, `sd` |
| `mid` (lean) | 12.44 | **0, MLB's**; freed once (-15 to 15) as a check | the bell's own lean |
| `sd` | 40.14 | 25 to 90 | `top`: wider strays go foul, so the share fair ties them |
- **Fit:** MLB's tracked touched balls, launch under 25, **even game ids only**, launch under 10 on tracked places (each half borrows places from its own half only), liners on written marks. Cells: hand x launch under 10 or 10 to 25 x five bands of exit speed x four of where the bell is aimed (10, 30, 51). In each, nine bins of 10 degrees and the foul: pooled multinomial likelihood. **Fit B (the one that counts): shape and share fair. Fit A, beside it: shape of fair balls alone.** If A meets the marks and B doesn't, shape and fouls can't both be had from the strays.
- **Read on odd game ids** and by year: the brief's rows. The pass line: 3 degrees at the middle mark (told line 2), each other mark printed whole. Nothing is chosen on the odd half.

## Readings
1. Share fair by lost (fifths of MLB's balls) and by the bat's direction (under -10, -10 to 0, 0 to 10, 10 up), launch under 10; MLB, the bench on MLB's swings, ours. Coverage of fouls by bat tracking and exit speed printed first. *Known beforehand:* a foul beaten down behind the plate is in MLB's; ours drops balls glanced back.
3. All touched balls; hard low (95 up, launch under 10); hard in the air (95 up, 25 up); soft (under 75, launch under 10): depth, direction, attack less launch, bat speed, 10 50 90. Then by depth band at launch under 10: share at 95 up, mean lost; and share of touched balls under 10.
   **Rule:** all touched balls' middle depth within .5 inch and hard grounders' not: the price (or the vertical miss by depth). All differ: the draw.
4. Ours through the bench, today and mended, all touched balls in (fouls drawn). Price, if named: our low balls weighted so that exit speed at each depth is MLB's. Draw, if named: our depth and direction moved by MLB's measured gap. In the air the change is read, not the level (731's trap).
5. Under 65 mph: who fields them, by MLB's own fielder shares by place; fouls a game.
**Errors:** the larger of the count's and the years' (seasons').

## Told by me
1. Share fair of the weakest fifth through the bench is **below** MLB's, by 3 of 100 or more: 6 in 10. 2. `lost` comes out over 9 and `at` under -5.5: 7 in 10. 3. Fit A and B part on `sd`, A wider: 6 in 10. 4. On the odd half the middle ball under 55 is within 3, both hands: 6 in 10. 5. All touched balls' middle depth is within .5 inch of MLB's: 4 in 10. 6. Every gate at once: 1 in 5; the likeliest miss is a hard low row.
