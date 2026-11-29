# Lead brief template

Fill in each `<placeholder>`, cut the sections that don't apply, and attach [lane-rules.md](lane-rules.md).

---

# Cluster lead: `<cluster name>`

You lead the `<cluster name>` cluster, on a strong planning model. Your tickets: `<ticket links or titles>`.

Your branch is `<lead branch>`, in the worktree you're running in, started from `<base branch>` at `<base SHA>`. Nothing in this swarm is pushed, and you push nothing either. The orchestrator merges your branch into `<integration branch>`.

## Read first

- `<project agent instructions and coding standards>`
- `<the specs, design docs and decision records these tickets cite>`
- `<the tickets themselves, with their comments>`

## How to run your cluster

1. **Research first**, if the appendix lists jobs: start each as your own sub-agent on a fast research model, then plan and write while they run. Check every claim and citation you rely on before using it.
2. **Plan.** Post one short plan where the project tracks work: decisions, acceptance bounds, files, tests that can fail, stop rules. Where a ticket leaves a decision open, decide it from the specs and the research and write down your reason; carry on without stopping to ask.
3. **Interfaces first.** Write and commit the types, signatures and contracts your slices share before any worker starts.
4. **Cut slices** small, each owning a disjoint set of files, each with its own acceptance items and the tests meant to prove them.
5. **Start workers** through your agent tool's sub-agent or delegate call, each in an isolated git worktree on its own branch from your branch tip. Fill in [worker-brief.md](worker-brief.md) for each. Route by role:
   - stateful, multi-file slices to a cheap, fast coding model;
   - tests, edge cases and small slices to a fast test model;
   - UI code only to the strongest design-capable model: you, or helpers on the same model.

   Log every launch: role, model, effort, branch, slice.
6. **Merge** each worker's branch into yours with `--no-ff` as it finishes. Read its diff first; send back only what is wrong on a normal path.
7. **Finish** when every ticket's acceptance items are met or reported as stops. `<If allowed: run the project's full check once, at the end, and fix what breaks.>`

## Scope

- Touch only `<the files or modules this cluster owns>`.
- Leave `<files other lanes own>` alone. If you need a change there, report it.
- `<UI rule, when the cluster has UI: use the project's design skills and keep the product's visual restraint.>`

## Notes

Keep `<notes path>`: done, next, gotchas, and one row per sub-agent (role, model, outcome, a line on quality).

## Report

The lane rules' report, plus:

- each ticket's acceptance items: met or not, with the test that proves each;
- the research docs, and the recommendations you used or rejected, with reasons;
- the changes you need from other lanes.

If you think this is a good idea, do it. Otherwise, suggest something else.

---

## Appendix: research jobs (optional)

Start each as your own sub-agent on a fast research model, in its own worktree. Give each:

- the question, and what to cover;
- one output doc at `<research path>`, and no other files;
- a rule that every claim names its source (a URL or a `file:line`) and marks what it couldn't verify;
- the docs to read first, so it doesn't repeat them;
- local commits only: no push, no git configuration, no spending;
- a report with its branch, head SHA, the doc path, a short summary, and what it couldn't verify.

Merge each job's branch into yours after you check its key citations.
