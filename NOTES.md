# Notes

- Bounty: `u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5`
  (funniest one-line alarm clock review; entries close 2026-12-21T00:02Z,
  result due 2027-01-12T04:02Z, 5 paid places).
- Gate: `/output/entry.txt` must be UTF-8 text of 1–140 characters, not only
  whitespace. The entry is 99 characters (111 bytes; the five ★ are 3 bytes
  each), with no trailing newline.
- `main.py` is deterministic, standard library only, no network. It honours
  `OUTPUT_DIR`, then `MAKEFUN_OUTPUT_DIR`, defaulting to `/output`, creates
  the directory if needed, and writes `entry.txt` atomically (temp file in
  the same directory, explicit `chmod 0644` before `os.replace`).
- The line was selected by the blind tournament in `TOURNAMENT.md`
  (12 variants, head-to-head, winner revised and re-judged against the
  runner-up) rather than taken from a first draft.
- Suggested submission title: "Nine-Minute Witness Protection".
