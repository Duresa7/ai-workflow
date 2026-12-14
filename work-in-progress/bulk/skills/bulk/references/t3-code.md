# Bulk in T3 Code

How each step of the skill maps onto T3 Code's orchestration tools. Load deferred T3 tools before calling them.

| Step | T3 Code |
|---|---|
| Find models | `orchestrator_capabilities`, once per thread, gives each provider instance, its models, and the option ids for effort and speed. Map the routing file's roles onto these. |
| Start a planner or writer | `delegate_task` with `target` (provider instance, model, options) and `isolation: "worktree"`, so each lane gets its own checkout. Read-only planners and reviewers can use `isolation: "shared"`. |
| Wait | Don't poll. A finished delegate wakes your thread with its result. Do other work, and end your turn when none is left. |
| Steer a running lane | `t3_thread_send` with `mode: "auto"`: it steers a running turn, or starts a new turn on an idle thread. |
| Resume a finished or stopped lane | `t3_thread_send` to its thread starts a fresh task there with its earlier context. To move a lane to another model, start a new `delegate_task`, and tell it to branch from the old lane's last commit and to read the old worktree's notes without editing them. |
| Stop a lane | `task_cancel` with the task id. Save its uncommitted work as a commit first. |
| Pull requests | `link_pull_request` for each pull request a lane opens, so the thread shows its state. |
| Schedule a later step | `schedule_task` with a one-time `runAt`, bound to your thread, to relaunch a lane at a set time. |
| Council seats | `delegate_task`, one per seat, in parallel, each read-only. |

Tell each delegate the effort and speed options explicitly; never rely on what it would inherit from you.
