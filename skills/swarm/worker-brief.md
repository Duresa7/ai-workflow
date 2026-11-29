# Worker brief template

A lead fills this in for each slice. Keep it self-contained: the worker sees nothing else. Attach [lane-rules.md](lane-rules.md).

---

# Slice: `<slice name>`

You write one slice of `<cluster name>`. Your branch is `<worker branch>`, in your own worktree, started from `<lead branch>` at `<lead SHA>`.

## The slice

- **Goal:** `<one or two sentences>`
- **Files you own:** `<exact paths>`. Edit nothing else.
- **Interfaces you build on:** `<paths of the committed interfaces>`. Change none of them; if one doesn't fit, stop and report.
- **Acceptance items**, each with the test meant to prove it:
  - `<item>`: `<test name>`
- **Read first:** `<the spec sections, docs and code this slice needs>`

## Steps

1. Confirm your branch is at `<lead SHA>` or later.
2. Write the tests first, so each one fails before your change.
3. Write the code until the slice's acceptance items are met.
4. Commit after every step.
5. Merge `<lead branch>`'s current tip into your branch before you report, and resolve any conflict inside your own files.

## Report

The lane rules' report. Keep it short; the lead reads your diff.

If you think this is a good idea, do it. Otherwise, suggest something else.
