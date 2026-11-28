# SPEC: <task name>

Copy this file to `SPEC.md`. Fill it in before asking an agent to write code. Keep it to one page if you can.

## 1. Problem

What are we solving, for whom, in two or three sentences?

## 2. Inputs

- Format(s):
- Where they come from:
- Size range:
- Known messiness:

## 3. Outputs

- Format:
- Where it goes:
- What "clean" means here:

## 4. Behaviour rules

One line per decision. These are the rules the tests will check.

| Situation | Rule |
|---|---|
| Empty file | |
| Header only | |
| Duplicate headers | |
| Headers that differ only by case or spaces | |
| Short rows | |
| Long rows | |
| Null-like tokens | |
| Exact duplicate rows | |
| Same id, different data | |
| Dates | |
| Amounts | |
| Encoding | |
| Delimiter | |

## 5. Out of scope

What this tool will not do (so the agent doesn't do it either).

## 6. Acceptance tests

- [ ] Every file in `data/` runs without a crash
- [ ] `01_clean_basic.csv` comes out byte-for-byte the same (idempotent)
- [ ] Running the cleaner on its own output changes nothing
- [ ] <add one per behaviour rule above>

## 7. Plan

Numbered steps, each small enough to review as one diff. Agree this with the agent before it writes code.

1.
2.
3.

## 8. Open questions

Things you still need to decide or ask about.
