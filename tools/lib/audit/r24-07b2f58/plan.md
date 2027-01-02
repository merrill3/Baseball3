# 7b2f58 (748): the plan, pushed before any count
Paper only. The rows of 721 and 742 that are printed in `state.md` were read first; no new row was. Catches: 742's (a pitcher's or infielder's catch, launch under 25, a man on, under two out, no bunts, Coors out), 2024 to 2026.

## The model: a race from the CATCH
For each catch and each runner k: margin = (his way back after the catch) - (when the ball is at his bag after the catch). P(out) = Phi(margin / sd).
- **The ball.** Caught at Savant's distance, along the marked direction (missing: that fielder's middle). *Own foot:* `runT(feet to the bag)`, 20 ft/s/s up to 26 ft/s. *Throw:* the later of `b + feet / 110` and the covering man's arrival, who starts at contact (.4 s, then `runT` from Savant's standing spot for that state, both batter's sides averaged) less the ball's seconds in the air. The quicker of the two.
- **Who covers:** first: the first baseman, standing at the bag when he holds (first only; first and third), else from his spot. Second: the nearer of the two middle men who didn't catch it. Third: the third baseman, else short.
- **The way back:** `W` for the man on first; second and third get the extra time of their longer lead (16.0, 19.5, 17 ft by `runT`: +.13 and +.04 s). Nothing is set from contact.
- **One runner a play, the surest:** the defense goes for the runner with the largest P; he is out with that P, the others never.
- **Going runners:** in neither (worth 1.0 of 31.0).
Taken from outside, fitted to nothing here: 20, 26, 110, .4, the leads, the spots.

## Five numbers, one after the other, each with its own contrast
| Number | Its own contrast in MLB's rows | Held when it is set |
|---|---|---|
| 1 `sd`, the spread | first only, first baseman's catches: the share he makes by his own foot, near half less far half by feet to the bag (two normal scores; seconds between the halves over scores between) | nothing |
| 2 `W`, the way back | first only, first baseman's own foot, all his catches (83.1) | sd |
| 3 `b`, release and the bar together ("looks sure"; "nobody" 42.6 is the same number) | first only, the pitcher's throw to first (57.4) | sd, W |
| 4 `g`, more way back for an unforced man on second when a ball of 90 mph up is caught 150 ft out or more | second only, over 1.2 s, the deep third (29.3) | sd, W, b |
| 5 `f`, more way back for a FORCED man on second, whole under 10 degrees, fading to none at 17 | at second, launch under 10: first taken less first empty (+18.9) | the other four |

**If 1 can't be read** (the near half isn't above the far half by more than one error): sd = .35 s, set here, and the report says so. A release and a bar for sureness can't be told apart from outs alone: one number. The fade of `f` and the 150 ft, 90 mph of `g` come from rows already printed (721, 742): a form chosen after those rows were seen.
Error of the model: 200 redraws of the catches, every number set again each time.

## Judging rows (none an input)
First only: **1** under .8 s, **2** .8 to 1.2, **3** over 1.2; **4** second baseman's catches, **5** short's, **6** third's. Second only: **7** over 1.2 s, the near third (6.8); **8** under 1.2 s. **9** Third only. First and second: **10** at first; **11** at second, 10 to 25 degrees; **12** the first baseman's own foot at first. **13** First and third, at first. **14** Bases full, any base. **15** The count a league-season on these catches.
- Rows 1 to 3 and 15 hold some of the inputs' catches (the brief asks for them); 4 to 6 are clean. Rows 1 to 3 and 4 to 6 are the same catches cut two ways.
- Error: MLB's (the larger of the count's and the three years') and the model's together; the miss by MLB's error alone is printed beside it. Under 30 catches: THIN, judges nothing. By year for both.
- **Pass: at most two of the 15 past two errors and none past three.** A right model passes 88 times in 100 (`chance.py`, from printed counts, before the model's own error, which makes it a little easier). Fewer than 15 readable rows: the same rule.

## Beside it
Ours today: 711's and 721's printed rows (no seasons of ours are on this machine). Where the missing plays are: MLB's plays by who and how, against today's rule read in the code. Checks first: 742's six rows; balls in play a game 51.3.

## Told beforehand, mine
1. First's three bands within two errors each: 2 in 5. 2. The sd can be read from near and far: 2 in 5. 3. Third's and short's throws to first come out too high: 3 in 5. 4. First and second, first baseman's own foot, within two errors of 21.7: 2 in 5. 5. The model passes: 1 in 8. 6. `f` comes out above 0: 9 in 10; between .1 and .5 s: 3 in 5.
