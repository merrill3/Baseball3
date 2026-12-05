# Finances: planning session (e) (Session 56)

M3's last area planning session (docs/plan.md, "M3's planning sessions"): the area's page map, its open questions, and phone and desktop samples. **Every decision here is Claude's default** unless it says "owner's choice". Nothing in the game's code changed.

## How to look at it
- `screens.jpg`: every sample on one sheet: phones at 390×844 and desktops at 1280×800, light and dark, four Home styles' header bands, the three pages and the contract block.
- `sample.html`: Finances, live, in the game's own shell on the Library sample's real season (`../library/data.js`: seed 1, the New York Bodegas on Sunday, July 4, 2027, 45-45). Open it from disk. `?style=skyline|seam|pinstripes|jersey` picks the band. Addresses: `#/finances` (the overview), `#/finances/contracts`, `#/finances/league`, `#/finances/block/<player id>` (a contract block, as the player page will show it; without an id, an arbitration player's). It never touches your saves. The shell's third tab still says Improve Team (step 3.3 renames it).
- **Invented in the sample:** contracts (the Front Office sample's stand-ins, `B3.itSample.contract` in `../improve/improve.js`, so both samples show your team the same salaries; the other 29 teams' scaled to land at 78–100% of their budgets), arbitration estimates, budgets (the rule below) and one released player still being paid.
- `node docs/look/finances/shoot.js` takes the 11 shots, checks for console errors and sideways scroll, and writes the board.
- Files: `finances.js` and `finances.css` (the pages; the figures are a draft of M7.1's logic), `sample.html`, `shoot.js`, `screens.jpg`. It reuses `../improve/improve.js` (the contracts) and the Library sample's `data.js` and `library.css` (the page bar's style).

## What the area is (DESIGN.md sections 5 and 9)
- **Owner's choices:** salary in $M, years left, a payroll budget per team; payroll always means the whole organization (the 26, the injured list, the reserves) plus released players still being paid; **Finances stay lightweight for now**; releasing a player means paying him to the end of his contract (blocked during the draft and when the roster would be too thin); team control (6 years to free agency, about 3 near the minimum, 3 arbitration years with automatic raises, tender or non-tender, extensions any time, minor-league free agency after 7 seasons); CPU teams follow the same rules; a contract is one block on the player page, reached from Manage Team, the Front Office and Finances; contract status is drawn by one shared function. **Revenue budgets and the luxury tax come after the release** (section 11).
- **Already placed by (d):** trades, signings, extensions, tenders and releases are the Front Office's (its "Your contracts" card lists the decisions and links payroll here); markets (each home city's metro population) are stored since step 2.1b for budgets.
- **Lessons from Baseball1** (reference only): three fixed budgets by market tier ($115M / $150M / $195M) and "a signing can't pass the budget" worked and were simple; its later plan worried about a rich-get-richer loop once budgets follow revenue, which is one more reason to keep them fixed here.

## The page map
Addresses `#/finances/<page>` (Claude's default). "Links in" lists where other areas point here.

| Page | Address | What it shows | Links out | Links in | Built |
|---|---|---|---|---|---|
| **Overview** | `#/finances` | **This season's money** (payroll, budget, room; one bar of the groups end to end against the budget's line; your payroll's and budget's ranks; the budget rule in a line); **the years ahead** (a column a season for five seasons: guaranteed, arbitration estimates, pre-arbitration; the budget's line; next year's room before replacing this winter's free agents); **your biggest contracts** (six, with the contract's one look; the best and least value per $M); **the league's payrolls** (30 bars with each budget's tick and the record) | Contracts, League, player pages, team pages, the Front Office (who leaves, who to keep) | the tab; the Front Office's "Your contracts" (payroll); Home in winter (tender day, later) | placeholder in 3.3; the page in M7.1 |
| **Contracts** | `#/finances/contracts` | Every contract in your organization in the Library's sortable table: player, position, age, overall, the contract's one look, each of five seasons' salary (estimates marked ~), the free-agent year; grouped The 26 · Injured list · Reserves · Released, still paid; filters; the payroll's line under it with the budget | player pages (each contract block) | the overview; the player page's contract block ("Your payroll and every contract") | M7.1 |
| **League** | `#/finances/league` | Every team's market, budget, payroll, room, record and payroll per win, sortable, yours striped | team pages | the overview's league card; a team page's payroll line (the Library's, M7.1) | M7.1 |
| Contract block | (the Library's player page) | Salary this season and the state in words; the one look in full (each season's box with its year and amount, to FA); big-league service; guaranteed still owed; next winter (tender or renewal); worth this season; **Extend…** and **Release…** (the Front Office's actions, M7: Release says what it costs first) | Finances | your rows here, Manage Team's Roster, the Front Office's contracts card | M7.1 (Extend M7.2) |

**Where Finances stops** (one home each): decisions on players (extend, tender, sign, trade, release) are the Front Office's, done on its pages or the contract block; the roster is Manage Team's; player and team pages are the Library's. Finances is the books: what you pay, what you may spend, what you owe later.

## The pages (the samples)
**The idea in one line:** the books on one page: what you pay this season against what you may spend, what you already owe in the years ahead, where the money goes, and how the league compares.

Decisions (Claude's defaults):
1. **Three pages, a page bar** (Overview · Contracts · League), as every area's. Why: light, but each has one job; Contracts is the long table, League the comparison.
2. **The budget from the market, the same every year:** 150 + 30 × ln(metro ÷ 3) $M, kept to $85–215M, to the nearest $5M (New York $205M, Sioux Falls $85M). Why: the owner's "lightweight"; revenue budgets are after the release; a fixed budget can't snowball (Baseball1's worry). M7.1 calibrates it against the salaries it builds.
3. **The budget rule** (owner's choice in question 2: by market; the details above are Claude's defaults). The sample's line on the rule shows the big-market version (the Bodegas).
4. **This season's money** as three big figures and one bar of the groups against the budget's line. Why: "how much can I spend" is the question you come with.
5. **The years ahead** as five columns with the budget's line: guaranteed solid, arbitration estimates striped, pre-arbitration outlined, and a sentence on next year's room. Why: a long contract's cost shows in the later years, which a single figure hides.
6. **The contract's one look** (DESIGN.md section 9's rule): a tag (Pre-arb · Arb 2/3 · Signed · Final year · Released) and a strip of boxes, a season each to free agency (the same three fills), ending in FA. Compact in rows, full in the contract block with each year's amount. One shared function draws it everywhere (Manage Team's Roster, the Front Office, the Library).
7. **Value per $M:** the biggest contracts with the 26's best and least value (WAR at his pace over salary). Why: one line that says whether the money works, without a new system.
8. **The league's payrolls:** 30 thin bars with each budget's tick and the record, linked to the League table. Why: where you stand in money, the way Manage Team's ranks show where you stand on the field.
9. **Phones:** one column (money, years, biggest, league); desktops (from 1100 px) the money, years and biggest at the left and the league at the right.
10. **Paper, as every dense page:** one design for every Home style, light and dark; team colors only in the chips and the accent.

## The open questions (answered by the owner in Session 56)
**The owner's answers:**
1. **Finances folds into the Front Office** (owner's choice; Claude had recommended keeping the tab). The tab bar has four tabs. Claude's defaults that follow: a **Finances** page in the Front Office's page bar (Overview · Trades · Free agency · Draft · Development · Finances), at `#/office/finances` with its own switch (Overview · Contracts · League: `#/office/finances/contracts`, `#/office/finances/league`); `#/finances` redirects there for old links; the pages as sampled.
2. **The budget rule depends on the market** (owner's choice, Session 56, clarified after the merge: "3" and "1" were the options Claude showed): **small markets get option 1, a hard budget** (stricter: no signing, trade or extension past it); **big markets get option 3, a soft budget with a luxury tax** (they may go over and pay for it); **middle markets in between**. Big markets have far higher budgets, and **the luxury tax narrows that gap**. **A league salary cap** (as an option, with the lockout and salary-cap talk in mind) is **parked for after the release** (owner's choice). Claude's defaults for the light version (M7.1 calibrates):
   - **Tiers by budget:** the 10 smallest budgets are small markets, the 10 biggest big, the rest middle.
   - **Small:** hard, as option 1 (raises already owed, such as arbitration or a player back from the injured list, may still go over; then nothing new until under).
   - **Middle:** new money may go up to 5% past the budget; any payroll past the budget is taxed.
   - **Big:** no limit on new money; any payroll past the budget is taxed.
   - **The luxury tax:** 25% of the payroll past the league's tax line ($190M, about the biggest budgets' level), and 25% of the payroll past the team's own budget for middle and big markets; since Finances has no cash or revenue, **the tax comes off the next season's budget**. A second year in a row over the line raises the rate to 40%. CPU teams follow the same rules (a big market's CPU goes over only when it buys).
   - Why: the owner's shape, with no new money system; taking the tax from next year's budget is what narrows the big markets' lead.
3. **The pages and the contract's one look as sampled** (owner's choice), open for change in M7.1.

Claude's recommendations as brought:
1. **Does Finances stay a tab while it is light?** *Recommended: keep it a tab* (Overview · Contracts · League as sampled): the owner chose five tabs always in the same place; the pages are light but each answers a real question; the tab grows when revenue budgets come. The other way: Finances becomes a Front Office page (`#/office/payroll`) and the bar has four tabs.
2. **The budget rule.** *Recommended: a hard budget for new money* (no signing, trade or extension past it; owed raises may push you over). Others: a soft budget (you may go over and the owner's patience or a tax pays for it: needs the luxury tax, after the release), or no limit for you (the budget only guides the CPU).
3. **The pages and the contract's one look as sampled**, open for change in M7.1. *Recommended: yes.*

## What the code has for it (the plan check)
- Has: each team's market (`B3.teams.list[].metro`, stored in step 2.1b "for budgets"); the 40 (the 26, the injured list, the reserves, `S.org`); ages, the overall and WAR (`B3.overall.of`, `.detail`); the shell's Finances tab and its placeholder line (`shell.js`' `TABS`, `pages.js`' `later`); the Library's table style (`.table`, `.scroller`).
- Doesn't have: contracts of any kind (salary, years, service time), money, budgets, releases, the year's rollover (M6), the player page (step 3.2) where the contract block lives, the Library's sortable table component (3.2).
- Stale or to fix: `pages.js`' placeholder says "A placeholder page comes in step 3.3" (3.3 replaces it). The Front Office sample's stand-in contracts give a $157M payroll for the Bodegas, fine for a $205M budget, but their salaries ignore the market; M7.1's real salaries must be fitted to the budgets (the league's payrolls about 75–100% of budget).

## The plan for the builds
- **Step 3.3, task 10 (grown):** with the Front Office's placeholder, **the Finances tab goes** (owner's choice: four tabs) and the Front Office's page bar gains **Finances** (`#/office/finances`, its switch Overview · Contracts · League, a line each saying it comes in M7.1); `#/finances` redirects there; How to play's chapter "The front office" mentions money.
- **M7.1** (contracts, budgets, payroll, releases, Finances page): contracts on every player (salary, years, service), the minimum salary, budgets by the rule, payroll by group and by year, the budget rule in every signing and trade check, releases (paid to the end; the draft and thin-roster blocks), the contract's one look as one shared function, the three pages and the contract block; a 10-season check of payrolls against budgets.
- **M7.2:** arbitration raises, tender day, extensions (the block's Extend), option years. M7.3–7.5 use the budget rule.

## Checks
- `node docs/look/finances/shoot.js` ran 11 shots (phones and desktops, light and dark, four styles' bands, the three pages and the block) with no console errors and no sideways scroll, from `file://`.
- Not verified: a real phone. The figures are stand-ins: they say nothing about M7.1's real salaries.
