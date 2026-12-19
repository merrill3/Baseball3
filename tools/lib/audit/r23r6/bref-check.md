# R2.3r6 fix (h): is Baseball-Reference's team ER the sum of its pitchers' ER? (state.md 337)

Method (written before reading): three team-seasons' B-Ref team pages (`/teams/NYY/2024`, `/teams/LAD/2025`, `/teams/SEA/2026`),
the Standard Pitching table (regular season): each pitcher's ER summed, against the Team Totals row's ER. Read through the
session's page reader (the shell's own fetch is refused for that host), so each row was read by a text extractor; the NYY
table was read twice and its rows' IP were summed as a completeness check. Three fetches of team pages, one re-read; no crawling.

| team-season | sum of pitchers' ER | Team Totals ER | Team Totals R | rows complete? |
|---|---|---|---|---|
| NYY 2024 | 607 | **604** | 668 | yes: the 33 rows' IP sum to 1452.2, the Team Totals IP |
| LAD 2025 | 632 | 633 | 683 | doubtful: a team total above the pitchers' sum can't happen under 9.16(i), so a row was misread or missed (not re-read) |
| SEA 2026 | 668 | 668 | 722 | no check |

**Reading:** NYY 2024's complete table gives a team total 3 ER under the pitchers' sum, in the direction 9.16(i)'s note says
(the reliever clause adds earned runs to relievers that the team-level reconstruction doesn't count). SEA 2026 is equal (a
season can have no such case). LAD's read is unreliable. **So B-Ref's team ER is not the sum of its pitchers' ER: it is a
team-level count.** Fork (h)'s second branch: the earned-share gate reads the **team-level** count, and the engine gains a
team-level count checked against key v2's team-level count by the same 0.2 %. (The band .9035–.9265 itself comes from
B-Ref's league page team totals, r4 314 (a), so it is already a team-level number.)
