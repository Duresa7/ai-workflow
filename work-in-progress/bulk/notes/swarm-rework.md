# Swarm rework (to do, after bulk)

On 2026-12-01 the owner described how `swarm` should work. It differs from `skills/dstack/swarm` today. Grill it and rework it separately.

## How the owner described it

- **For cheap models.** A cheap model can't hold one big task spread across a codebase, so the work is cut small.
- **A planner** cuts everything into small slices and gives each one to an executor.
- **Researchers, searchers and discoverers** are cheap, fast models that find things in the codebase or do quick research. They assist the planner. The planner may also do work itself.
- **Executors:** five or ten cheap models, one slice each.
- **A reviewer swarm** checks all the work once the executors finish, and hands its findings to the planner.
- **The loop:** the planner sends out a fixer swarm for the findings. It runs review, then fix, then review again, until the reviewers find nothing.

## How it differs from today's skill

- Today's skill has cluster leads, with workers under each lead. The described one has one planner over all the executors.
- Today the review loop is optional and runs on owner request. In the described one it is the core of the skill and runs until clean.
- Today's skill has one full check at the end and hands over to the owner unpushed. Keep that, or decide otherwise in the grilling.
- The researcher role should be explicit, serving the planner.
