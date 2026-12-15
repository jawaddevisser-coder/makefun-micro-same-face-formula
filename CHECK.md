# Check

- Gate: `/output/entry.txt` UTF-8, 1-1000 characters, non-whitespace.
- Run grader-style twice as user `nobody`, cwd `/`, read-only script dir, `MAKEFUN_OUTPUT_DIR` set to a writable temp dir: `python3 -P -s main.py`.
- Both runs exit 0 and produce byte-identical `entry.txt` within the character limit.
- Fallback order in `main.py`: `$MAKEFUN_OUTPUT_DIR/entry.txt`, then `/output/entry.txt`, then beside the script; `OSError` on one target falls through to the next.
- Files: main.py, README.md (linked make.fun/rank/reward badges), LICENSE (MIT), CHECK.md, STRATEGY.md, .gitignore, .makefun/freshness.json, .makefun/owner.json.
