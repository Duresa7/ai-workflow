# Review loop

An optional pass after the swarm, run by the orchestrator or a review orchestrator it starts. Reviewers only review and fixers only fix, in rounds, until a round finds nothing new.

## Set up

1. **Split** the merged diff (`git diff <main>...<integration branch>`) into N parts of about the same size, each a set of files one reviewer owns. Give one part to the docs and to a sweep of every new test for tests that can't fail.
2. **Branch.** Fixes go on a review branch per integration branch. Only you merge the review branch back.
3. **Pick models.** Reviewers and fixers can share a cheap model, but a reviewer from a different model family than the writers catches more. Log every launch.

## Each round

1. **Review.** Start N reviewers, read-only, each with a self-contained brief: its files, the base and head to diff, the coding standards, the tickets and specs to check against, and the findings already raised in earlier rounds so it reports only new ones. Round 1 reports **every** finding. Each finding gives `file:line`, a severity, and for a blocker the normal-path input that triggers it.
2. **Verify** every finding yourself against the code and the spec before anyone fixes it. Drop the ones that don't hold, with a line on why. A blocker that names no triggering input is a follow-up.
3. **Sort** the confirmed findings:
   - **fix now:** every confirmed finding, blockers and follow-ups alike;
   - **checklist:** only findings that need a decision, are too big for this loop, or would loosen a check. They go in one checklist, low priority, one checkbox each with `file:line`.
4. **Fix.** Cut the fixes into slices with disjoint files and start N fixers, or fix a few lines yourself. Merge their branches into the review branch.
5. **Check.** Run the full check once, after the round's fixes are merged. Keep it green, with every check as strict as before.

## What counts as a blocker

Wrong behaviour on a normal path, a data leak, data loss, a crash, a broken build on a target platform, or a test that can't fail. Everything else is a follow-up.

## Stop

- **Done:** a full round finds nothing new to fix.
- **Churn guard:** a finding that comes back after its fix goes to you, not to a fixer; decide it or put it on the checklist. Two rounds in a row with only cosmetic findings stop the loop.
- **Owner's cap:** if the owner set a round limit, stop there and report what remains, with your call on each.

## Record

Keep one row per reviewer and fixer per round: the part, the findings raised, confirmed and dropped, the lines changed, and a line on quality.

## Report

- each review branch, its head SHA and its check result;
- per round, the blockers: `file:line`, the triggering input, fixed or not, and the fixing commit;
- the dropped findings, one line each on why;
- the checklist's location;
- the reviewer and fixer table.
