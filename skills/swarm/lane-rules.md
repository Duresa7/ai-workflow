# Lane rules

Attach these to every lead and worker brief. Replace each `<placeholder>`.

## Before you write

- Read the project's agent instructions and coding standards.
- Work only in your own worktree, on `<your branch>`, started from `<base branch>` at `<base SHA>` or later. Check with `git log -1` before your first edit.
- Write a short plan: the decisions, the acceptance bounds, the files you'll touch, the tests that can fail, and your stop rules. Post it where the project tracks work, or put it at the top of your notes file.

## What lanes do during the swarm

- **Commit locally after every step.**
- **Run no build and no test suite**, unless your brief allows one check at the end. The orchestrator runs one full check after everything is merged.
- **Push nothing, open no pull request, request no review.**

## While you write

- Write tests that can fail, and name the test meant to prove each acceptance item.
- Keep every correctness check as strict as it was: thresholds, golden data, invariants, assertions. A change that would need a looser one is a stop.
- Stay inside your scope. Stop and report when the work needs a change to a design, an interface another lane owns, or a number with no source.
- Keep `<notes path>`, outside version control, with what's done, what's next and the gotchas. If a usage limit stops you, the next session resumes from it on the same branch.

## Never

- Skip hooks (`--no-verify`), change git configuration, force-push a shared branch, or rewrite main-branch history.
- Commit on the main branch, an integration branch, or another lane's branch or worktree.
- Put a secret in a commit, a note or a report. Spend money, or act on an external service your brief doesn't name.

## Report

- your branch and head SHA;
- the files changed;
- each acceptance item, with the test meant to prove it;
- the decisions the orchestrator should know about;
- any stops, with what you need to continue;
- picture paths, if your work shows on screen.
