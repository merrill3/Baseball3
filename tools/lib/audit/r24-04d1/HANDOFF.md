# 4d1 (739): hand-off
1. **Ours:** `sh play.sh`. 2. **MLB:** `sh fetch.sh 2024 2025 2026`, `sh oc.sh`, `sh fetch.sh 2022 2023 2021` (about 45 s a file, 220 files; resumes). 3. `python3 -I -B part0.py NAME`, `part1.py NAME`, `TM="0.91 0.56 0.8" part2.py NAME` (TM: miss of target on even ids, odd ids, 525a's, from part 1), `part2b.py NAMES`; NAME is `joined`, `off`, `2024_2025_2026` or `2021_2022_2023`; results in `out/`. The report is `state.md` 739.
**Traps:** a first call on a NAME caches its frame in /root/w: delete it if more files arrive. Our four seasons all say 2027: the reader keeps them apart by seed.
**2021 to 2023:** read. `part2.py` on them: only its H lines hold (the sum would use 2024 to 2026's target).
