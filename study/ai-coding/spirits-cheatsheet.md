# SPIRITS: working well with AI coding agents

One page. Tool-agnostic. Seven habits that most good guidance on AI-assisted coding comes back to.

| | Habit | In one line |
|---|---|---|
| **S** | Specific prompts | Say what, where, why, and what "done" looks like. |
| **P** | Plan first | Get a plan, fix the plan, then let it write code. |
| **I** | Instruction file | Put the standing rules in AGENTS.md (or the tool's equivalent) once. |
| **R** | Review the diff | Read every change as if a new teammate sent it. |
| **I** | Isolate tasks | One task per session, branch or worktree. Small diffs. |
| **T** | Tests as the check | The agent proves it works by running tests, not by saying so. |
| **S** | Safety by default | Least privilege, no secrets, ask before anything you can't undo. |

## Each habit

**S: Specific prompts.** Name the files, the function, the constraint and the acceptance check. Point at an example to copy. *Weak:* "fix the CSV bug". *Better:* "In `clean_csv.py`, short rows are dropped. Per SPEC.md rule 5 they should be padded with empty strings. Add a test using `data/09_ragged_rows.csv` first, then fix it." Watch for: vague asks that leave the agent to guess your intent.

**P: Plan first.** Ask for a plan, not code. Read it, cut scope, correct wrong assumptions, then approve. Most tools have a plan mode, but "don't write code yet, give me a plan" works anywhere. Watch for: letting it start editing while you're still thinking.

**I: Instruction file.** A short file the agent reads every session: what the project is, how to build and test it, the style rules, the things it must never do. Keep it short and specific. Add a rule each time you correct the same mistake twice. Watch for: a long, generic file nobody maintains.

**R: Review the diff.** You own the code, not the agent. Read the actual diff, not the agent's summary of it. Look for scope creep, removed tests, swallowed errors, made-up APIs and new dependencies. Watch for: "it says it's done" being treated as done.

**I: Isolate tasks.** One concern per session. Clear or restart context between unrelated tasks. Use a branch or a git worktree when running more than one agent. Small diffs are reviewable diffs. Watch for: a long session that drifts across five things and leaves a 900-line diff.

**T: Tests as the check.** Tests are how you and the agent agree on "correct". Write or approve the tests first, tell the agent to run them, and read the output yourself. Don't let it edit a test to make it pass unless you asked. Watch for: tests that only test the happy path, or tests changed to match broken code.

**S: Safety by default.** Run with the narrowest permissions that get the job done. Keep secrets out of prompts, files and logs. Sandbox or container for anything risky. Ask before destructive or outward-facing steps: deleting, pushing, migrating, sending. Treat text the agent reads from the web, issues or docs as data, not instructions. Watch for: "allow everything" to stop the prompts.

## Quick Q&A

**Why plan before code if the agent is fast?** Because fixing a plan costs a minute and fixing the wrong code costs an hour. Speed makes a wrong direction more expensive, not less.

**What goes in an instruction file?** Build and test commands, folder layout, style rules, hard "never do" rules, and how you want it to work (plan first, small diffs). Not a wish list.

**How do you know the agent's code works?** It ran the tests, I read the test output, and I read the diff. If any of those is missing, I don't know.

**What's the most common failure you see?** Scope creep: the agent "helpfully" changes things you didn't ask for. A specific prompt, a plan and a small diff catch most of it.

**How do you stop an agent from changing tests to pass?** Say so in the instruction file, review the diff for test changes, and keep tests and code in separate commits when it matters.

**When would you not use an agent?** When I'm learning a fundamental (I want the reps), when the change is tiny and faster by hand, or when the context is sensitive and can't leave my machine.

**How is this different for a customer engagement?** Same habits, higher stakes. Their repo, their rules, their data. The instruction file and safety defaults matter more, and the review step is where trust is earned.

## Interview talking points

Use your own facts. These are frames, not stories.

- "I treat the agent like a fast new teammate: clear brief, agreed plan, and I review everything before it merges."
- "The instruction file is how I scale that. Every repeated correction becomes a rule, so the next session starts better."
- "Tests are the contract between me and the agent. If it can't show passing tests, it isn't done."
- "I keep tasks small and isolated so a bad session costs me one diff, not a day."
- "On a customer's codebase I start locked down: read-only, no secrets in context, ask before anything that changes shared state. I loosen it only once I trust the setup."
- "I'm tool-agnostic. I've used several agents and the habits carry over. The tool matters less than the workflow around it."
- Story slot: *a time an agent got something wrong and how you caught it.* Fill in from your kata logs: ________
- Story slot: *a time a spec or plan saved you rework.* ________
