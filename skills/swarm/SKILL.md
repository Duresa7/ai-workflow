---
name: swarm
description: Build a large batch of work in one parallel push, with an orchestrator, cluster leads and cheap workers in isolated worktrees, and one full check at the end in place of per-change review. Use when the user says "swarm" or "swarm day", or wants many tickets built at once and accepts one big check over review rounds.
---

# Swarm

A swarm trades per-change review rounds for throughput. Many **lanes** write in parallel, nobody builds, pushes or reviews while they write, and one full check at the end catches what broke. You are the **orchestrator**: you split the work, brief the leads, merge their branches and own the final check.

## When to swarm

Swarm when all of these hold:

- the work is many tickets whose interfaces can be settled up front;
- the tickets fall into **clusters** that touch mostly different files;
- the project has a full check you trust (build, tests, lint);
- the owner accepts one big check, and an optional review loop, in place of a review on every change.

Work otherwise when one open design question gates everything, or the work is a single tightly coupled change. Name these risks to the owner before you start:

- **Merge conflicts** where clusters share a file. Interfaces first and disjoint slices keep them small; the ones left are yours to resolve.
- **A red end-of-day check** with a whole day's changes in the diff. You fix it, so leave room for it.
- **Shared blind spots.** Reviewers on the same model as the writers miss the same things. Mix model families in the review loop where you can.

## Roles

Route by role and capability, never by brand. Map each role to the best fit among the models your agent tool offers.

| Role | Capability | Does |
|---|---|---|
| Orchestrator | you | splits, briefs, keeps the integration branches, merges, runs the final check |
| Cluster lead | strong planning model | plans, writes interfaces first, cuts slices with disjoint files, starts workers, merges slices |
| Coding worker | cheap, fast coding model | stateful, multi-file slices |
| Fast worker | fast research or test model | tests, edge cases, small slices, research |
| UI writer | strongest design-capable model | every line of UI code: the lead itself, or helpers on the same model |

Research that feeds a lane runs as **that lead's own sub-agents**. Put the research briefs in the lead's brief as an appendix; the lead starts them first, checks the claims it relies on, and folds the findings in. You start no research for a lane yourself.

## Steps

1. **Split** the work into clusters, one lead per cluster, each on its own branch. Order them in **layers**: a cluster that depends on another starts from the integration branch after that cluster is merged.
2. **Branch.** Create one local integration branch per milestone from the main branch, with no upstream. Only you commit on it.
3. **Start the leads.** Fill in [lead-brief.md](lead-brief.md) for each, attach [lane-rules.md](lane-rules.md), and start it through your agent tool's sub-agent or delegate call in an isolated git worktree. **Log every launch**: role, model, effort, branch, task, and the session id. Leads brief their workers from [worker-brief.md](worker-brief.md).
4. **Merge** each lead's branch into its integration branch with `--no-ff` as it finishes. Resolve conflicts by keeping both sides' intent; a conflict that needs a design call stops for you. Start the next layer once its base is merged.
5. **Check once** with [end-of-day.md](end-of-day.md). Fix every break with each check kept as strict as it was, until the check is green. **Park** the integration branches green.
6. **Hand over.** Pushing, pull requests and landing wait for the owner. Report the integration branches and head SHAs, the check results, what each lead finished, every stop, and every leftover.
7. **Review loop**, only when the owner asks for one: [review-loop.md](review-loop.md).

The swarm is done when every integration branch is green on the full check, nothing is pushed, and the report names everything left.

## Guardrails

These hold for you and every lane:

- Keep every correctness check as strict as it was: thresholds, golden data, invariants, assertions. A fix that would need a looser one is a stop, reported to the owner.
- A lane stops and reports when the work needs a design change, an interface another lane owns, or a number with no source.
- Every lane keeps a notes file (done, next, gotchas) and commits after every step, so a usage limit loses nothing. A stopped lane resumes from its notes, on the same branch and model.
- Force-push no shared branch, rewrite no main-branch history, skip no hook.
- Briefs, notes and reports carry no secrets: point at where a credential lives, never at its value.
- Check every claim from a research worker that you act on; fast models can be wrong.
