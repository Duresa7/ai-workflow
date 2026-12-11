# pstack

Lauren Tan's (poteto's) [pstack](https://github.com/cursor/plugins/tree/main/pstack), 16 skills adapted for T3 Code, Claude Code, and Codex. The other pstack templates are in [`sources/cursor/`](../../sources/cursor).

## Skills

Commands run only when you type them. Helpers load on their own when the agent or another skill needs them.

| Skill | Kind | What it does | Needs |
|---|---|---|---|
| [`create-verification-skill`](./create-verification-skill/SKILL.md) | command | Writes a skill in your project that starts the app and uses it like a person would, to prove features work. Seeds a feature map, one file per feature. | — |
| [`maintain-verification-skill`](./maintain-verification-skill/SKILL.md) | command | Checks the feature map against the app as it is now, and ships at most one PR of proven fixes. | the skill `create-verification-skill` wrote |
| [`create-formal-verification-skill`](./create-formal-verification-skill/SKILL.md) | command | Proves one risky promise in the code (a race, retry, state machine, or parser) with a model checker or prover, and writes a project skill that reruns the check. | `statechart` for TLA+ models, if installed |
| [`maintain-formal-verification-skill`](./maintain-formal-verification-skill/SKILL.md) | command | After code changes, brings the formal check back in line and says whether each failure is a stale check or a real bug. | the skill `create-formal-verification-skill` wrote |
| [`no-comments`](./no-comments/SKILL.md) | command | Runs `comment-sicko` on a diff, then fixes the code the deleted comments were excusing. | `comment-sicko.md`, `why`, `architect`, `principle-fix-root-causes`, `principle-redesign-from-first-principles` |
| [`teach-code`](./teach-code/SKILL.md) (pstack's `teach`) | command | Explains a change or subsystem in plain words, building the picture one diagram at a time. | `how`, `why`, `unslop` |
| [`fan-out`](./fan-out/SKILL.md) (pstack's `swarm`) | command | Sends N workers in parallel, over slices of a job or as a race, and returns one report. | — |
| [`how`](./how/SKILL.md) | helper | Explains how code works, through one read-only subagent. | — |
| [`why`](./why/SKILL.md) | helper | Explains why code is built a certain way, from its commits and PR discussions. | — |
| [`architect`](./architect/SKILL.md) | helper | Sketches two designs before code is written and picks one. | — |
| [`unslop`](./unslop/SKILL.md) | helper | Numbered rules for plain technical prose. | — |
| [`typescript-best-practices`](./typescript-best-practices/SKILL.md) | helper | TypeScript rules for `.ts` and `.tsx` files, with examples in `references/patterns.md`. | `principle-type-system-discipline`, `principle-boundary-discipline` |
| [`principle-type-system-discipline`](./principle-type-system-discipline/SKILL.md) | helper | Make impossible states impossible to express in types. | — |
| [`principle-boundary-discipline`](./principle-boundary-discipline/SKILL.md) | helper | Check data where it enters the program, and trust the types inside. | — |
| [`principle-fix-root-causes`](./principle-fix-root-causes/SKILL.md) | helper | Fix the first place the system went wrong, not where the symptom showed up. | — |
| [`principle-redesign-from-first-principles`](./principle-redesign-from-first-principles/SKILL.md) | helper | Build a new requirement in as if it had been there from the start. | — |

None of these 16 ship scripts. The only bundled files are the examples in `create-verification-skill/references/` and `typescript-best-practices/references/`, which are copied.
