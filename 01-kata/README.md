# Kata 01: clean a messy CSV

**Do this with an AI coding agent.** The point isn't the cleaner. The point is practising the SPIRITS habits on a task small enough to finish in an evening and messy enough to go wrong.

## The brief

Someone hands you a folder of CSV exports from "a few different systems". They want one tool that reads any of them and writes a clean, consistent CSV plus a short report of what it changed.

Build `clean_csv.py`:

```bash
python3 clean_csv.py data/09_ragged_rows.csv --out out/09_ragged_rows.csv
```

It should:

1. Read the file safely, whatever the encoding, delimiter or line endings.
2. Write a UTF-8 CSV with `\n` line endings, a single header row and consistent quoting.
3. Print (or write as JSON) a report: rows read, rows written, rows dropped and why, columns renamed, values changed.
4. Never crash on any file in `data/`. Empty and header-only files are valid inputs.
5. Exit non-zero only when it truly can't produce output, with a message that says why.

That's deliberately vague. Real customer asks are. **Your first job is to turn it into a spec.**

## Questions your spec has to answer

Don't let the agent answer these for you. Decide, write it down, then build.

- Duplicate headers: keep both with a suffix (`email`, `email_2`)? Merge? Fail?
- Are `City` and `city` the same column? What about ` email `?
- Ragged rows: pad short rows? Drop them? Put extra fields where?
- Which tokens count as null? Do you convert them to empty strings?
- Exact duplicate rows: drop? Rows with the same `id` but different data: keep, drop, or flag?
- Dates: normalise to ISO 8601? What do you do with `03/04/2026`, which could be March or April?
- Amounts: strip currency symbols and units? What about `1 234,56`?
- Encoding: how do you detect it without a third-party library? What if you guess wrong?
- Should the cleaner be idempotent (cleaning a clean file changes nothing)? Hint: yes, and `01_clean_basic.csv` is there to check it.

## Files

| Path | What it is |
|---|---|
| `SPEC_TEMPLATE.md` | Copy to `SPEC.md` and fill in before any code |
| `LOG.md` | Write in this as you go. One entry per session. |
| `data/` | 13 messy test files. See `data/MANIFEST.md`. |
| `tools/generate_messy_csv.py` | Rebuilds `data/`, or makes bigger files with `--rows 50000` |

## Rules for this kata

- Standard library Python only.
- Spec and plan first. The agent doesn't write code until the plan is approved.
- Tests first. At least one test per file in `data/`.
- Review every diff before accepting it. Note in the log anything you rejected and why.
- Do it twice, with two different agent tools, and compare.

## Stretch

- Stream the file so a 50,000-row input doesn't load into memory at once.
- Add a `--strict` mode that fails on anything it would have silently fixed.
- Write the report as JSON and add a test that checks its shape.
