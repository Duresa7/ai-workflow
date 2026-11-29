# End-of-day checklist

The orchestrator runs this once every lead's branch is merged. Work through it in order; each box is done only when its condition holds.

## Merge

- [ ] Every lead has reported, or is recorded as stopped with its reason.
- [ ] Every finished lead branch is merged into its integration branch with `--no-ff`.
- [ ] Every conflict is resolved, keeping both sides' intent, and each resolution is listed for the report.
- [ ] No lane has committed on an integration branch or the main branch.

## Check

- [ ] The project's full check ran on each integration branch: build, every test suite, lint, and any repo rule checks.
- [ ] Every failure has a fix committed on the integration branch, or on a fix branch merged into it.
- [ ] Every correctness check is as strict as it was at the start. Diff the test and threshold files to prove it.
- [ ] The full check ran again after the last fix, and it is green.

## Park

- [ ] Each integration branch's head SHA and check result are recorded.
- [ ] Nothing is pushed; pushing, pull requests and landing wait for the owner.
- [ ] Worker and lead branches and worktrees are kept until their work is on the main branch.

## Report

- [ ] The integration branches, their head SHAs, and the check results with counts.
- [ ] Per lead: the tickets done in full, the ones partly done, and the stops.
- [ ] The conflicts and how each was resolved.
- [ ] The decisions made on the owner's behalf, with reasons.
- [ ] The launch log: every lead and worker, with role, model and outcome.
- [ ] The leftovers, filed wherever the project tracks work.
