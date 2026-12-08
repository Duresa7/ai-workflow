# cursor

All of Lauren Tan's (poteto's) [pstack](https://github.com/cursor/plugins/tree/main/pstack), the `pstack/` folder of `cursor/plugins` at `ecaecf2`: all 60 skills, both agents (`comment-sicko.md`, `poteto-agent.md`), the guide (`docs/`), and the Cursor-only automation pack (`automations/`). pstack's own README is not copied, because this file takes its name. Read it upstream.

`skills/pstack/` holds working copies of the 16 skills in use. Everything else stays here as a template.

## In use

Commands run only when you type them. Helpers load on their own when the agent or another skill needs them.

| Copy in `skills/pstack/` | Kind | What it does | Needs |
|---|---|---|---|
| `create-verification-skill` | command | Writes a skill in your project that starts the app and uses it like a person would, to prove features work. Seeds a feature map, one file per feature. | — |
| `maintain-verification-skill` | command | Checks the feature map against the app as it is now, and ships at most one PR of proven fixes. | the skill `create-verification-skill` wrote |
| `create-formal-verification-skill` | command | Proves one risky promise in the code (a race, retry, state machine, or parser) with a model checker or prover, and writes a project skill that reruns the check. | `statechart` for TLA+ models, if installed |
| `maintain-formal-verification-skill` | command | After code changes, brings the formal check back in line and says whether each failure is a stale check or a real bug. | the skill `create-formal-verification-skill` wrote |
| `no-comments` | command | Runs `comment-sicko` on a diff, then fixes the code the deleted comments were excusing. | `comment-sicko.md`, `why`, `architect`, `principle-fix-root-causes`, `principle-redesign-from-first-principles` |
| `teach-code` (pstack's `teach`) | command | Explains a change or subsystem in plain words, building the picture one diagram at a time. | `how`, `why`, `unslop` |
| `fan-out` (pstack's `swarm`) | command | Sends N workers in parallel, over slices of a job or as a race, and returns one report. | — |
| `how` | helper | Explains how code works, through one read-only subagent. | — |
| `why` | helper | Explains why code is built a certain way, from its commits and PR discussions. | — |
| `architect` | helper | Sketches two designs before code is written and picks one. | — |
| `unslop` | helper | Numbered rules for plain technical prose. | — |
| `typescript-best-practices` | helper | TypeScript rules for `.ts` and `.tsx` files, with examples in `references/patterns.md`. | `principle-type-system-discipline`, `principle-boundary-discipline` |
| `principle-type-system-discipline` | helper | Make impossible states impossible to express in types. | — |
| `principle-boundary-discipline` | helper | Check data where it enters the program, and trust the types inside. | — |
| `principle-fix-root-causes` | helper | Fix the first place the system went wrong, not where the symptom showed up. | — |
| `principle-redesign-from-first-principles` | helper | Build a new requirement in as if it had been there from the start. | — |

None of these 16 ship scripts. The only bundled files are the examples in `create-verification-skill/references/` and `typescript-best-practices/references/`, which are copied.

## Changes in `skills/pstack/`

- **Helpers load on their own.** Upstream marks every skill `disable-model-invocation: true`, which makes it a typed command that no other skill can open. The helpers drop that line. Each copy also has an `agents/openai.yaml`, and the commands set `allow_implicit_invocation: false` in it, so Codex treats them as typed-only too.
- **Subagents work in any host.** Upstream calls Cursor's `Task` tool. The copies say "spawn a subagent", which the host maps to its own tool: `delegate_task` in T3 Code, `Agent` in Claude Code, subagents in Codex. `no-comments` keeps `comment-sicko.md` in its own folder and starts an ordinary subagent that reads it. `fan-out` uses `delegate_task` in T3 Code, so a race can put each worker on a different provider. Elsewhere it uses the host's own subagent tool.
- **Renamed:** `teach` became `teach-code`, because `skills/mattpocock/teach` is a different skill (a multi-session course in a workspace folder). `swarm` became `fan-out`, because `skills/dstack/swarm` is a different skill (builds a batch of tickets in parallel worktrees).
- **No Cursor setup.** Generated verify skills go in `.claude/skills/` on Claude Code and `.agents/skills/` on Codex, not `.cursor/skills/`. `fan-out` drops Cursor's model sheet and cloud agents: workers run on the chat's model unless you name others.
- **`unslop` is narrowed** to "use when another skill says to write through unslop", so it does not compete with `no-ai-slop` and `avoid-ai-writing`.
- **From [pstack-claude](https://github.com/michael-denyer/pstack-claude):** `comment-sicko` marks a comment `HOLD` instead of deleting it when the comment states a rule set by a dependency, platform, vendor, or protocol that it cannot confirm or refute. `maintain-formal-verification-skill` says that the app-driving `verify-<app>` skill is not a formal check.
- **Pointers to skills not in use are gone or optional:** `poteto-mode`, `arena`, and the image tool in `teach-code` (used only when the host has one). `statechart` is used only when installed.

## The rest of pstack

**Main skill**

- `poteto-mode`: reads your task, picks one of 22 playbooks (bug fix, feature, perf, shipping, overnight run, and so on), and calls the other skills as steps need them. Built around Cursor's tools and model names.
- `poteto-help`: asks what you are trying to do and points you at a skill or playbook.
- `setup-pstack`: writes the model choice for each role (code, review panels, workers) to a config file.
- `automate-me`: reads your past chats and drafts your own `<name>-mode` skill.
- `figure-it-out`: designs a step-by-step playbook when none of the 22 fits.

**Before starting**

- `in-your-own-words`: the agent says your goal back before it begins.
- `sharpen`: rewrites your prompt to ask for what an expert would do. Does not do the task.
- `reframe`: when you cannot name what you are building, finds the expert terms for it, with real projects as examples.
- `recall`: rebuilds your recent context on a topic from chat history.

**Understanding code**

- `blast-radius`: for a small-looking change, finds what else it could break, and proves the safety claim by running code.

**Building**

- `arena`: several agents attempt the same task, then the best parts are combined.
- `tdd`: write the failing test first, then the fix.
- `show-me-your-work`: logs each decision to a file you can review later.
- `statechart`: draws a TLA+ model or Lean proof as a Mermaid diagram, with bug paths in plain words. Ships about 500 TypeScript files and installs Java and TLC on first run.

**Review and quality**

- `interrogate`: models from different vendors try to break a diff, and only findings a run proves are kept.
- `benchmark-checklist`: checks a speed measurement before you trust it.
- `correct`: finds mistakes you keep correcting, and turns each into a lint, type, or test.
- `no-prose`: trims bloated agent docs, and replaces written rules with real checks.
- `reflect`: after a long task, saves what was learned as skill edits.

**Writing and catching up**

- `bro`: restates the last message in plain words.
- `technical-writing`: rules for docs, READMEs, PR descriptions, and commit messages.
- `ketchup`: what changed in the chat since your last message, and what is waiting on you.
- `ketchup-video`: `ketchup` as a short video of slides.
- `make-bot-ui`: builds a dashboard whose buttons wake a Grok bot over a webhook.

**The other 20 principles** (one rule each)

- Core: `laziness-protocol` (smallest change, prefer deleting), `foundational-thinking` (data structures first), `attack-the-premise` (when two fixes fail the same way, test their shared assumption), `subtract-before-you-add`, `minimize-reader-load` (fewer layers, less hidden state), `outcome-oriented-execution` (no throwaway compatibility code mid-migration), `experience-first`, `exhaust-the-design-space` (two or three prototypes before committing), `build-the-lever` (write the tool instead of working by hand).
- Architecture: `model-the-domain` (rules in data structures, not scattered conditionals), `make-operations-idempotent`, `migrate-callers-then-delete-legacy-apis`, `separate-before-serializing-shared-state` (remove sharing before adding locks).
- Verification: `prove-it-works` (check the real thing, not "it compiles"), `sequence-verifiable-units` (small checked steps), `test-behavior-not-implementation`, `explain-the-number` (know what limits a measurement).
- Delegation: `guard-the-context-window` (bulk work goes to subagents), `never-block-on-the-human` (ask only before irreversible actions).
- Meta: `encode-lessons-in-structure` (a lint or check beats more text).

**Agents:** `comment-sicko.md` is the comment reviewer `no-comments` runs. `poteto-agent.md` is the subagent wrapper `poteto-mode` uses.
