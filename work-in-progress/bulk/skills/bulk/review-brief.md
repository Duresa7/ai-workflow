# Review brief template

One reviewer per pull request, all started together in the combined review. Fill in each `<placeholder>`.

---

# Review: pull request `<number>`, round `<n>`

You review `<pull request>`, written by `<writer model family>`. You review only: don't write code, push, change labels or merge, unless this brief says **reviewer fixes**.

## Read

- The pull request, its comments and its diff. Read files at its head without checking out its branch.
- `<project coding standards>`, `<review checklist>`, and the project's definition of a blocker.
- `<the issues it closes>`, and `<the plan it followed>`, if any.

## Round 1 lists everything

Report every finding in one go.

- **A blocker** is any of these:
  - wrong behaviour on a normal path;
  - a crash;
  - a secret or data leak;
  - data loss;
  - a broken build on a target platform;
  - a test that can't fail.

  Each blocker names **the normal-path input that triggers it**, and its file and line. A finding without one is a follow-up.
- **Follow-ups** are everything else: rare edge cases, hardening, style. They go in one checklist, not one issue each.
- Also check:
  - every `Closes` is done in full;
  - every number has a source;
  - no correctness check was loosened;
  - each listed plan correction cites its source.

## Later rounds

Check only the fixes: the diff since `<last reviewed SHA>`, and whether each earlier blocker is fixed. A new blocker must be a regression the fix introduced. Don't reopen what passed.

## If this brief says reviewer fixes

Fix each blocker yourself on the pull request's branch:
1. Run the build and the project's check, then push.
2. Post what you found and what you changed.
3. Put the follow-ups in one low-priority checklist issue.

## Output

Post one comment on the pull request, starting `Review (<model>, round <n>): PASS` or `FAIL`, then the blockers and the follow-ups. Reply with the same verdict and lists.
