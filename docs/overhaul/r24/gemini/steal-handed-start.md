# Outside question 28: what the steal's "handed start" is (written and sent Dec 30, 2026)
From `state.md` 674, 674a, 674b. A problem with no known cause (the owner's rule). The steal's build does not wait for it: the lever needs only what is measured.

```
I'm building a baseball simulation whose stolen bases are checked against MLB's public tracking data (Baseball Savant's basestealing, pitcher running game and catcher throwing pages, 2024 to 2026). Please use web search, and keep apart (a) what is published or measured, with the source, the years and the number of plays; (b) your own reasoning; (c) guesses. Say plainly where nothing is known. Push back where our framing looks wrong.

WHAT MLB SHOWS (counted by us from Savant's lists of steal attempts of second base, first base alone occupied, delayed steals left out: 8,478 attempts in three seasons)
1. Savant gives each attempt the runner's distance off first base at the moment the pitch is released. Its mean is 22.9 ft. Most attempts sit close to that (the middle 90 of 100 between 18.5 and 28.5 ft).
2. But there is a second, separate hump. The count of attempts thins out by 12 to 14 ft past the mean, then rises again: about 1.4 of 100 attempts have the runner 35 to 48 ft off first at release (the middle of the hump is 40 ft, almost half way to second). I call these early breaks. None of the 121 was caught. The catcher made no throw on 96 of 100.
3. A further 3.2 of 100 attempts are "big jumps", 29 to 35 ft off first at release. Fewer than 1 in 100 is caught.
4. Per chance, every kind of runner gets them equally. Savant counts each runner's chances to steal second. Per 1,000 chances, by the runner's sprint speed from under 26 ft/s to 29 and up: ordinary attempts are 3.1, 7.5, 15.8, 28.9, 48.0 (a fifteen-fold rise); early breaks are .41, .31, .24, .24, .27 (flat); big jumps are .75, .61, .69, .56, .49 (flat). So about a fifth of a slow runner's attempts are these, and about 1 in 100 of a fast runner's.
5. They are not one pitcher's habit: the number of pitcher-seasons with two or more early breaks or big jumps against them is what chance alone gives (14 seen, 14.5 expected).
6. The pitcher's hand matters a lot: early breaks are 1.8 of 100 attempts off right-handers and .3 off left-handers; big jumps 3.7 and 1.6.
7. They do not go with the score (about the same from three runs behind to four ahead), the inning or the year, and only slightly with two out.
8. Pickoffs per 1,000 chances rise with the runner's speed from .2 to 2.1, like ordinary attempts, so they do not look like the failures of early breaks.
9. Savant's own count of pickoff throws or step-offs before the attempt is 0 on every row of these lists, so we can't see whether the pitcher had used up the two disengagements the 2023 rule allows.

OUR SIMULATION
10. Every attempt's start is drawn from one bell curve. We have no early breaks at all, too many attempts a little ahead and a little behind, and our slow runners attempt on ordinary starts.

QUESTIONS
1. What is an attempt where the runner is 35 to 48 ft off first when the pitch is released? Candidates we can think of: the runner breaks while a right-hander is set and not looking (a "walking lead" or going on first movement of a slow leg kick); the pitcher has used both disengagements, so the runner takes a huge lead; the first baseman is playing behind the runner; a pitch from the windup with a man on first; a timing error in the tracking (release stamped late). Which of these does film or published reporting support, and in what shares if anyone has counted?
2. Why would it be equally common per chance for a slow runner and a fast one, and not one pitcher's habit? Does that point to the defence (not holding the runner) more than to the runner or the pitcher?
3. Why six times as common off right-handers?
4. What happens when it fails? If the pitcher steps off or throws over while the runner is 30 ft off, how is that scored (pickoff, caught stealing, a rundown), and would it be missing from a catcher's list of attempts? Is there any count of such outs?
5. Did the 2023 rules (two disengagements, bigger bases, the pitch clock) create or multiply these? Is there a published count of steals after the second disengagement?
6. Why does the catcher make no throw on about 10 to 13 of 100 ordinary attempts where the runner had no special start (a pitch in the dirt, the batter in the way, a bobbled exchange, a conceded base)? Any published breakdown?
7. Anything we are not asking that we should.

Please write your whole answer in plain text: no LaTeX, no markdown tables or special symbols; spell formulas out in ordinary characters.
```
