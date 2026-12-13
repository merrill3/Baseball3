# Brief for an outside design tool: three Savant-style mockups

You are designing for **Diamond Dash**, a browser baseball game (fictional players and teams only; never real MLB names). Make **one self-contained HTML file** per mockup: inline CSS and JavaScript, no libraries, no build step, no network requests, made-up data inside the file. It must look right at 1280×800 (desktop) and 390×844 (phone), with no sideways scroll on the phone.

**Style:** dark background (#121212-ish), light text, one accent color; plain system fonts; numbers right-aligned. Never call a player "he", "him" or "his" in any text: use "the player", "the pitcher" or the role.

## Mockup 1: percentile bars for stats
A player's stats list (about 12 rows: xwOBA, xBA, xSLG, Avg exit velocity, Barrel %, Hard-hit %, K %, BB %, Whiff %, Chase %, Squared-up %, Sprint speed). Each row: the stat's name, the player's value, and a horizontal bar whose length is the league percentile (1–100). The bar's color runs blue (low) → grey (50) → red (high), and the percentile number sits at the bar's end, so the meaning never depends on color alone. Where lower is better (K %, Whiff %, Chase %), the percentile is already flipped (a low K % is a high percentile).

## Mockup 2: pitch location as a scatter
A strike zone seen from the catcher (the zone box, the plate below it), with about 300 sampled pitches drawn as small semi-transparent dots, one color per pitch type (four-seam, slider, change-up, curveball), and a legend you can click to show or hide a type. A second view, toggled by a button: the same pitches as a smoothed heat map for one chosen type.

## Mockup 3: a pitch's spin split
For each of five pitches (four-seam, sinker, cutter, sweeper, curveball), one row: the pitch's name, speed (mph), spin (rpm), and a **stacked bar** that shares the spin out as ride (backspin), break (sidespin) and gyro (no movement), each part labeled with its percent. Example shapes: a riding four-seamer about 85 / 10 / 5; a sweeper about 15 / 55 / 30; a gyro slider about 5 / 25 / 70.

## Return
The HTML files and a two-line note on any choices you made. They are mockups: the game's own code will rebuild them on its own data.
