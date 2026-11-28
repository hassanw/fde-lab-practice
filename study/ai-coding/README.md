# AI-coding study kit

| File | Use |
|---|---|
| `spirits-cheatsheet.md` | The one-pager. Read it first. |
| `habits.md` | How I actually want to work. Reread weekly. |
| `flashcards.csv` | Import into Anki. |
| `flashcards-quizlet.tsv` | Paste into Quizlet. |

## Importing the flashcards

**Anki (desktop 2.1.55 or later):** File > Import > `flashcards.csv`. The header lines at the top tell Anki the separator, the columns and which column holds tags, so it should map Front, Back and Tags on its own. Pick the Basic note type and a deck, then Import. On older versions, delete the four `#` lines first and map the columns by hand.

**Quizlet:** Create > Import. Open `flashcards-quizlet.tsv` in a text editor, copy everything, paste it in. Set "Between term and definition" to Tab and "Between cards" to New line.

## Quiz cadence

Day 1, day 3, then weekly. Anki will reschedule on its own once you start, but do the day-3 pass even if it doesn't ask.
