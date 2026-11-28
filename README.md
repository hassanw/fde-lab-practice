# fde-lab

My learning-in-public repo while I prepare for Forward Deployed Engineer and Applied AI Architect roles.

I've spent 15+ years in data and AI. This repo is where I sharpen the parts that matter for deployed, customer-facing engineering: working well with AI coding agents, keeping core software skills sharp without them, and building small, honest projects in the open.

Nothing in here comes from my employer. Everything is my own personal work on public tools and made-up data.

## How it's organised

| Folder | What's in it |
|---|---|
| `docs/weeks/` | One note per week: the goal, the tasks, and what I actually did |
| `01-kata/`, `02-kata/`, ... | Small, repeatable exercises done *with* an AI coding agent, to practise good habits |
| `swe/` | Exercises done *without* AI, to keep fundamentals sharp |
| `study/` | Cheat sheets, flashcards and notes |

## Ground rules

- Tool-agnostic. I rotate between several coding agents and frameworks. Notes say which tool I used, but the exercises don't depend on one.
- Specs before code. Each kata starts with a written spec and a plan.
- Tests are the check. If it isn't tested, it isn't done.
- Logs are honest. The kata logs record what went wrong as well as what worked.
- Standard library Python where possible, so anything here runs with a plain `python3`.

## Running things

```bash
# kata 01: regenerate the messy test data
python3 01-kata/tools/generate_messy_csv.py --out 01-kata/data

# swe 01: run the LRU cache tests for a stage
cd swe/01-lru-cache && python3 -m unittest test_stage1 -v
```

## Weeks

- [Week 1: AI-coding habits, a CSV kata, and an LRU cache](docs/weeks/week-01.md)
