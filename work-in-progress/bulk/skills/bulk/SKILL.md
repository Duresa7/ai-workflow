---
name: bulk
description: Work through a large batch of issues, such as a milestone, in one parallel wave. Each lane goes to the model that fits its task and opens its own pull request, then one combined code review and one combined council cover every PR before they land. Use when the user says "bulk" or "bulk wave", or wants many issues done at once without a review or council round per task.
---

# Bulk

A bulk wave takes a large batch of issues in one parallel push, with each piece written by the model that suits it. Every lane builds and tests its own work and opens its own pull request, then **waits**. Once every pull request is up, **one combined code review** covers all of them, followed by **one combined council** for the ones that need it. Only then does anything land.

You are the **orchestrator**. You plan the wave, start the lanes, run the review and the council, land the pull requests, and report.

## Bulk or swarm

| | Bulk | Swarm |
|---|---|---|
| Work | many issues of mixed kinds | many tickets cut into small slices |
| Models | any tier, each lane on the model that fits it | mostly cheap models |
| Unit | one pull request per lane | slices merged into integration branches |
| Checks | each lane builds and tests its own work | one full check at the end |
| Review | one combined round, then fix checks only | reviewer and fixer swarms loop until clean |
| Landing | per pull request, after review and council | handed to the owner |

Bulk works best when the issues fall into lanes that mostly touch different files and each lane can be checked on its own. If one open design question gates everything, settle it first.

## Roles

Name roles, not brands. The project maps each role to models in its own routing file. Point at it in the wave plan, for example `docs/agents/routing.md`. If the project has none, write the mapping into the wave plan and ask the owner to confirm it.

| Role | Does |
|---|---|
| Orchestrator | you: plans the wave, starts lanes, runs the review and council, lands, reports |
| Planner | writes a plan that a plan-following writer can carry out step by step |
| Self-planning writer | plans its own lane, posts the plan, then writes it |
| Plan-following writer | writes from a planner's plan and stops on the plan's stop rules |
| Reviewer | reviews a pull request; always from a different model family than its writer |
| Council seat | one of three seats in the combined council, each from a different provider |

The routing file may mark a writer role **reviewer fixes**. Pull requests from that role get a reviewer that also fixes the blockers it finds, instead of sending them back to the writer.

## Steps

### 1. Plan the wave

1. List every open issue in scope. Mark each one ready, blocked (with what blocks it), or already done (close it with a pointer to the work).
2. **Fold related issues into lanes.** Fold issues that touch the same files and need the same kind of reviewer. Make **one pull request per lane**; a lane opens a second pull request only when its work splits cleanly, such as a data asset and then the code that uses it.
3. For each lane, pick the writer role and model, the reviewer, whether it needs a planner, and what it waits on.
4. Fill in [wave-plan.md](wave-plan.md) and show it to the owner as one table. **Wait for the owner's go.** This is the one required stop before launch. Apply the owner's changes, then launch.

### 2. Launch

- **Planners first** for plan-following writers. Give each the [planner-brief.md](planner-brief.md). When a plan is posted, start its writer with the plan.
- **Self-planning writers** start straight away and post their own plan before writing code.
- Start every writer through your agent tool's sub-agent or delegate call, in an isolated git worktree, with [lane-rules.md](lane-rules.md) and its own brief: issues, branch, files it owns, files other lanes own, the checks to run, and the pictures to post if the work shows on screen.
- **Log every launch:** lane, role, model, effort, branch, issues, session id.
- Report the routing table to the owner.

### 3. Run the lanes

- Each lane plans, writes, builds, runs its tests, runs the project's pre-push or local check, opens its pull request, and **holds**. It requests no review.
- A lane that finishes early starts its next queued step, such as the next issue in a chain, instead of waiting.
- **Dependencies:**
  - Work that needs another lane's code branches from that lane's pull request branch, and its pull request says it stacks on that one.
  - Work that needs everything landed, such as acceptance captures or a final benchmark, is a **tail step** after landing.
- **Stops:** a lane stops and reports when the work needs a design change, an interface another lane owns, or a number with no source. Decide what you can from the project's docs, the issue and the code, record the decision on the issue, and send the lane on. Take what you can't decide to the owner.
- Report each launch, stop, and pull request going up as it happens.

### 4. One combined review

Start it when every lane has a pull request up, or has reported a block you can't clear this wave.

1. Start all the reviewers at once, one per pull request. Each is from a different model family than the writer, and gets the [review-brief.md](review-brief.md).
2. **Round 1 lists everything.** Blockers go back to the writer, or are fixed by the reviewer for a "reviewer fixes" writer role. Every other finding goes into one low-priority checklist issue per pull request.
3. **Later rounds check only the fixes**, against each earlier blocker. A new blocker in a later round must be a regression the fix introduced.
4. **Three rounds at most.** After a third fail, stop that pull request and give the owner the choice: land it with follow-ups, narrow it, or change the approach.
5. Record each pass where the project's landing tool expects it.

### 5. One combined council

Use the `council` skill for the seats and verdicts. Bulk adds these rules:

- **Scope:** whatever the project's instructions send to a council, such as look or UI changes and hard-to-reverse decisions. If they say nothing, only hard-to-reverse decisions go: public interfaces, data formats, core models. Design-only pull requests, like a proposed decision record, go in the same round.
- **One round for everything in scope.** Each seat gives a verdict per pull request, against the evidence the project uses: reference images, footage, measurements.
- **All three seats must say SHIP.** On NOT YET, tell the owner at once. The writer fixes the named objections, and only the seats that objected re-check those fixes. There is no full second round.

### 6. Land

- Land one pull request at a time through the project's merge command, in dependency order. Merge the main branch into a pull request that conflicts, resolve the conflict keeping both sides' intent, run the local check again, and land it.
- If the project names no merge command, hand the approved pull requests to the owner with their order.
- Clean up each landed lane's worktree and branch.

### 7. Tail steps and report

- Run the tail steps on the landed main branch, through the same review and council rules when they need them.
- Report the following:
  - the pull requests landed, with the issues each closed;
  - every follow-up and checklist issue;
  - every decision you made for the owner, with its reason;
  - the launch log: lane, role, model, outcome;
  - what is left, and what it waits on.

## Reporting

Report on each event: a launch, a stop, a pull request going up, a review result, a council verdict, a landing. Each report includes a lane table:

| Lane | Model | Step | Waits on |
|---|---|---|---|
| `<lane>` | `<model>` | `<n/total>: <current step>` | `<lane or event, or ->` |

Steps are checkable events: planned, written, checked, pull request up, review pass, council pass, landed. Give progress as steps done, never as time estimates.

## Guardrails

These hold for you and every lane:

- Keep every correctness check as strict as it was: thresholds, golden data, invariants, assertions. A change that would need a looser one is a stop, reported to the owner.
- Every lane keeps a notes file (done, next, gotchas) and commits after every step, so a stopped lane can resume from its notes on the same branch.
- Never force-push the main branch, rewrite its history, or skip a hook.
- Briefs, notes and reports carry no secrets: point at where a credential lives, never at its value.
- A reviewer never reviews work from its own model family.

## Tool notes

[references/t3-code.md](references/t3-code.md) shows how each step maps onto T3 Code's orchestration tools.
