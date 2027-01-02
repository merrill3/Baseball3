# Hand-off from 7b2y3d3 (751): arm `y8` (own counts plus ten plays of 747's chain); tests; the loader's refusals. All parts done. Report: `state.md` 751
**Arms:** `arms/y8.json` (`3465cbbb` seed 7, `5ace56cc` seed 8), `y8n.json` (`8dd628a9`, `5d2acdbb`), `y8f.json` (`5599409e`, `a473a45c`).
From nothing, about an hour: MLB's side as `../r24-07b2y3d/HANDOFF.md` 1; `arm751.py`, `mlb751.py`; `sh setup751.sh`; `sh play751.sh hit y8 y7 joined3 y8n joined3n y8f`, then `gb` and `st` with `y8 y7 joined3 joined3n`; `read751.py`, `states751.py`, `guard751.py`; the mirror's `r24-07b2f` `prep.py`, `oaaprep.py`, `join.py`; `rows751.py gb|st` one at a time.
## Traps
- One queue of seasons at a time; `rows751.py st` before all its seasons are whole stops at a missing file, `read751.py` doesn't check.
- `mutrun751.py` copies the whole `js/`; give it a job count that leaves room for what else runs.
- The chances' sum differs by 10 a season by luck: read the chance a draw (`guard751.py`).
