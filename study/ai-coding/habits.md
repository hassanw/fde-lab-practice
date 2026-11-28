# Habits note

How I actually want to work with coding agents, in my own words. Update this when something changes, not on a schedule.

## Before each session

- What's the one thing this session is for? Write it down in a line.
- Is the instruction file still right for this repo?
- Am I on a clean branch or worktree?

## The loop

1. Write the ask: what, where, why, and how I'll know it's done.
2. Ask for a plan. Don't let it write code yet.
3. Fix the plan. Cut scope. Approve.
4. Tests first, or at least agree what the tests will check.
5. Let it work in small steps. Run the tests after each.
6. Read the diff myself. Reject what I didn't ask for.
7. Commit with a message I wrote or at least read.
8. Note anything worth turning into a rule in AGENTS.md.

## Things I want to stop doing

- Accepting a summary instead of reading the diff.
- Letting one session drift across several tasks.
- Clicking "allow" on permission prompts without reading them.
- Skipping the plan because the task "looks easy".

## Signs a session has gone wrong

- The diff touches files I didn't mention.
- It changed a test and the test now passes.
- It's confident about an API I haven't seen before.
- I've corrected the same thing twice. (Stop, update the instruction file, start a fresh session.)

## No-AI days

Some practice is deliberately without AI (everything in `swe/`). That's not anti-tool. It's so I know which skills are mine and which are borrowed, and so I can still think clearly in an interview with no assistant.

## Review cadence

- Flashcards: day 1, day 3, then weekly.
- This note: reread at the end of each week during the retro.
