# Lane rules

Attach these to every writer's brief. Replace each `<placeholder>`.

## Before you write

- Read the project's agent instructions, coding standards and review checklist.
- Work only in your own worktree, on `<your branch>`, started from `<base branch>` at `<base SHA>` or later. Check with `git log -1` before your first edit. If you stack on another lane, start from `<that lane's branch>` instead.
- **Plan:**
  - **Self-planning writer:** post a short plan where the project tracks work: decisions, acceptance bounds, the files you'll touch, the tests that can fail, the pictures, and your stop rules. Don't wait for approval; start once it's posted.
  - **Plan-following writer:** follow `<plan link>` step by step. Where its test setup or tolerance doesn't match the code, you may correct it if you can cite the source (a code line, a doc, a formula). List each correction under **Plan corrections** in your pull request. Anything else stops.

## While you write

- Commit after every step.
- Keep `<notes path>`, outside version control, with what's done, what's next and the gotchas.
- Write tests that can fail, and name the test that proves each acceptance item.
- Keep every correctness check as strict as it was: thresholds, golden data, invariants, assertions.
- Stay inside your files. Leave `<files other lanes own>` alone.
- Run the project's build and the tests your change affects. If the project limits how many lanes build at once, follow that limit.

## Stop and report instead of improvising if

- the work needs a change to a design or a public interface beyond your issues;
- a number has no source;
- you'd need a file another lane owns;
- a test can't be made to pass without loosening a correctness check.

## Finish

1. Run the project's pre-push or local check and fix every failure.
2. Push your branch and open the pull request yourself. Its body holds:
   - the issues it closes in full, and the ones it is only part of;
   - the check result;
   - the review checklist items you checked;
   - plan corrections, if any;
   - pictures, if your work shows on screen.
3. **Hold.** Request no review, and don't merge. The orchestrator runs one combined review for the whole wave.
4. If your brief queues a next step, start it now.

## Never

- Skip hooks (`--no-verify`), change git configuration, force-push the main branch, or rewrite its history.
- Commit on the main branch or another lane's branch or worktree.
- Put a secret in a commit, a note or a report. Spend money, or act on an external service your brief doesn't name.

## Report

- the pull request link and head SHA;
- each acceptance item: met or not, with its test and result;
- the check result and test counts;
- the picture paths, if any;
- plan corrections and any decision the orchestrator should know about;
- any stop, with what you need to continue.
