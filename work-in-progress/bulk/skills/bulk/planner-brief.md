# Planner brief template

Fill in each `<placeholder>` and cut what doesn't apply.

---

# Planner: `<lane name>`

You write the plan that a plan-following writer, `<writer role>`, will carry out. You write **no code** and make no commits. You may read the code, the issues, the docs and the history, and run read-only commands.

Your writer follows a plan well when every build, test and ordering step is spelled out, and improvises badly. So:

## The plan

Post it as one comment on `<lead issue>`. Keep it short: decisions, bounds and stops, not guessed code.

- **Decisions:** each design choice, made, with its source: a code line, a decision record, a measurement, a paper or a reference image.
- **Files:** the files to change, and `<files other lanes own>`, which the writer must not touch.
- **Steps, in order:** each ends in a checkable event, such as a build, a test passing or a picture posted. Name the exact commands.
- **Tests that can fail**, with pass bounds and where each bound comes from.
- **Pictures**, if the work shows on screen: which ones, at which views, beside which references.
- **Skills** that fit, from the project's list.
- **Stop rules:** when the writer must stop and report rather than improvise.
- **Branch and anything else the project numbers**, from this brief: `<branch>`, `<other ids>`.

Label the issues in progress, with the branch name, if the project tracks that.

## Read first

- `<issues, with their comments>`
- `<specs, decision records and earlier work these issues cite>`
- `<project agent instructions>`

## Report

- the plan's link;
- a one-paragraph summary;
- any call the orchestrator or the owner must make that the plan couldn't settle.
