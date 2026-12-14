# bulk

One skill, [`bulk`](skills/bulk/SKILL.md), for taking a large batch of issues, such as a milestone, in one parallel wave. Each lane goes to the model that fits its task and opens its own pull request, then one combined code review and one combined council cover every pull request before they land.

| File | Holds |
|---|---|
| `SKILL.md` | the steps: plan the wave, launch, run the lanes, one review, one council, land, tail steps |
| `lane-rules.md` | what every writer does: plan, write, check, open the pull request, hold |
| `planner-brief.md` | the brief for a planner writing a plan that a plan-following writer can carry out |
| `review-brief.md` | the brief for each reviewer in the combined review |
| `wave-plan.md` | the plan table shown to the owner before launch |
| `references/t3-code.md` | how each step maps onto T3 Code's orchestration tools |

## Where it stands

Drafted on 2026-12-01 from a grilling session, after running the workflow by hand on a game project's milestone wave. Next: use it on one real wave, fix what it misses, then move it to `skills/dstack/bulk/`.

## Decisions from the grilling

- A separate skill from `swarm`. Swarm is cheap models on finely cut slices with a reviewer and fixer loop; bulk is mixed model tiers, one pull request per lane, one review and one council.
- One pull request per lane. A lane opens a second one only for a clean split.
- Roles, not brands. Each project maps roles to models in its own routing file.
- The owner approves the wave plan before launch. That is the one required stop.
- The combined review starts once every pull request is up or blocked. Round 1 lists everything; later rounds check fixes only; three rounds at most.
- The council comes from the `council` skill, plus three rules: one combined round, all three seats must say SHIP, and only the seats that objected re-check.
- Council scope comes from the project's rules. The default is hard-to-reverse decisions only.
- A writer role can be marked "reviewer fixes" in the routing file.
- Dependent work stacks on its prerequisite's branch; work that needs everything landed runs as a tail step.
- The orchestrator lands each pull request through the project's merge command, or hands over when the project has none.
- No usage-limit or account rules: the skill stays general. T3 Code specifics live in one reference file.
- Progress is reported on each event, with a lane table, counted in steps, never in time.
