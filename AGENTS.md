# AGENTS.md

Instructions for any AI coding agent working in this repo (Claude Code, Codex, Gemini CLI, Antigravity or anything else that reads this file). If your tool looks for a different filename, symlink it to this one rather than copying it.

## What this repo is

A personal learning repo. Most folders are small exercises. Code here should be short, readable and well tested, not clever.

## Before you write code

1. Read the task's `README.md` and `SPEC.md` (if there is one).
2. Propose a short plan and wait for me to approve it. Don't start editing until I say go.
3. If the spec is unclear, ask. Don't guess at behaviour the spec doesn't cover.

## While you work

- Keep changes inside the folder for the current task. Don't touch other exercises.
- Python 3.11+, standard library only unless the spec says otherwise.
- Write or update tests first, then the code that makes them pass.
- Run the tests yourself and show me the output. Don't claim something passes without running it.
- Keep each change small enough that I can review the diff in a few minutes.

## Hard rules

- **Never touch `swe/`.** Those exercises are done by hand without AI. Don't read them for hints, don't edit them, don't suggest solutions.
- Never add secrets, tokens, real customer data or anything from my employer.
- Don't install packages, run network calls, or delete files outside the task folder without asking.
- Don't commit or push. I review and commit myself.

## Commands

```bash
python3 -m unittest discover -s <task-folder> -v
python3 01-kata/tools/generate_messy_csv.py --out 01-kata/data
```

## Style

- Plain function names, type hints, short docstrings.
- Errors should say what went wrong and which input caused it.
- No print-debugging left in committed code.
