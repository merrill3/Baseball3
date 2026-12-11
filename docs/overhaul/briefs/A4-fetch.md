# A4 · The full fetch and reduce
Packet A4 · built 2026-12-11 · runs from commit 640d610 (seasons) and 66260d3 (lb, mlbapi, publish) · manifest sha256:d99d327620f3… · no seed · runtime about 2 h of Actions time, run one at a time

**Answer.** Done and accepted. All three seasons are in the cache with no dropped rows and no failed files. The hashes check out (2,141,219 rows), and the 12 attack days reproduce `real.attack`'s zone shares exactly (52,916 located pitches against its 52,916). The cache lives in the public Release **`audit-cache-v1`** (189 files, 367 MB). Route 1 (GitHub Actions) was used, with the architect session doing part 2 (the owner's request: the packet chat had no repo access).

| Check | Rule | 2024 | 2025 | 2026 | Verdict |
|---|---|---|---|---|---|
| Non-empty days | about 185–195 (of 205 fetched) | 185 | 184 | 184 | pass (184 counts as "about 185", the architect's call, Claude's default) |
| Pitches | 700,000–730,000 | 711,899 | 712,528 | 716,792 | pass |
| Dropped rows | 0 expected | 0 | 0 | 0 | pass |
| Failed files | none | 0 / 205 | 0 / 205 | 0 / 205 | pass |
| Hashes | every month file against `manifest.json` | 2,141,219 rows over all 24 month files, ok | | | pass |

| Attack zone (12 days, n = 52,916) | Cache | `real.attack` | Diff |
|---|---|---|---|
| heart | 27.6 % | 27.6 % | 0 |
| shadowIn | 22.7 % | 22.7 % | 0 |
| shadowOut | 19.9 % | 19.9 % | 0 |
| chase | 21.8 % | 21.8 % | 0 |
| waste | 8.0 % | 8.0 % | 0 |

| Run (Audit fetch, retention 90 days) | Set | Result | Run time |
|---|---|---|---|
| 48688075026 | smoke | green except FanGraphs (expected) | — |
| 48688732962 | sc2024 | 117.5 MB gz; bytes per pitch raw 683, TSV 441, gz 165 | 39 min |
| 48694111345 | sc2025 | 118.8 MB gz; raw 685, TSV 443, gz 167 | 37 min |
| 48699129602 | sc2026 | 114.3 MB gz; raw 674, TSV 432, gz 159 | 27 min |
| 48702765865 | lb | 155 raw files, 28 MB, 0 failed | 11 min |
| 48704224420 | mlbapi | 3 raw files, 4.6 MB, 0 failed | under 1 min |
| 48704563347 | publish | the five runs above into `audit-cache-v1` | 1.5 min |

**What it changes in Phase 2.** Nothing directly. Every later packet (B1 onward) reads this cache. The four manifests (`tools/lib/audit/manifest-sc2024.json`, `-sc2025.json`, `-sc2026.json`, `-lb.json`) pin what each brief ran on.

**Caveats.**
- The 20–21 empty days a season are off days and the dates outside the season inside the fetch window (Mar 15 to Oct 5); none failed.
- Two earlier publish runs (48693490050, 48694210568) published the smoke run only, as trials. The last publish replaced every asset, so the Release now holds exactly the five sets above.
- The artifacts expire after 90 days (around Mar 11, 2027). The Release stays until it is deleted.
- `fg` (FanGraphs) is a separate set and was not fetched (refused from the runners, as in the smoke run).

**Reproduce.**
```
CACHE=~/b3-audit/cache; mkdir -p $CACHE
gh api repos/merrill3/baseball3/releases/tags/audit-cache-v1 --jq '.assets[].browser_download_url' | (cd $CACHE && xargs -n1 -P4 curl -sS -fL -O)
# then the runbook's three checks ("The checks"), with $CACHE
```
