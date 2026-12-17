# Skills

94 skills organized by category. To install the originals from each author's repo, see [INSTALL.md](./INSTALL.md). On disk they're grouped by author:

| Folder | Author |
|---|---|
| [`dstack/`](./dstack) | My own skills |
| [`jobstack/`](./jobstack) | My own job-application skills: `resume` and `cover-letter` |
| [`mattpocock/`](./mattpocock) | Matt Pocock |
| [`emil/`](./emil) | Emil Kowalski |
| [`tstack/`](./tstack) | Theo (t3dotgg) |
| [`pstack/`](./pstack) | Lauren Tan (poteto), from [cursor/plugins](https://github.com/cursor/plugins/tree/main/pstack) |
| [`vercel-labs/`](./vercel-labs) | Vercel Labs |
| [`no-ai-slop-writing/`](./no-ai-slop-writing) | Writing cleanup: `no-ai-slop` (Peter Yang) and `avoid-ai-writing` (Conor Bronsdon) |
| [`anthropics/`](./anthropics) | Anthropic (frontend-design) |


- [Design & Animation](#design--animation) (20)
- [Planning & Engineering](#planning--engineering) (29)
- [Code Review & PRs](#code-review--prs) (13)
- [Verification](#verification) (4)
- [Writing](#writing) (7)
- [Job Applications](#job-applications) (2)
- [Workflow & Tooling](#workflow--tooling) (19)

---

## Design & Animation

- **[frontend-design](./anthropics/frontend-design/SKILL.md)** — Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography, and making choices that don't read as templated defaults.
- **[emil-design-eng](./emil/emil-design-eng/SKILL.md)** — The main design-engineering skill, consisting of mostly animation plus design advice.
- **[apple-design](./emil/apple-design/SKILL.md)** — Apple's principles for interface design and fluid motion, distilled from WWDC design talks and translated for the web.
- **[ui-prototype](./emil/ui-prototype/SKILL.md)** — Build multiple different versions of a UI piece you describe and go through them using a switcher.
- **[pick-ui-library](./emil/pick-ui-library/SKILL.md)** — Have your agent pick the right library for the task based on trusted libraries, instead of hand-rolling a toast component or installing an abandoned package.
- **[mobile-native](./emil/mobile-native/SKILL.md)** — Make your web app feel native on a phone: sticky hover states, tap highlight flashes, the `100vh` bug, inputs that zoom the page, laggy taps, safe areas, and the small fixes that separate a website from an app.
- **[break-ui](./emil/break-ui/SKILL.md)** — Try to break the UI you built with worst-case data: long names, unusual emails, one-letter names, huge counts, empty lists, and long labels.
- **[fix-layout-shift](./emil/fix-layout-shift/SKILL.md)** — Find and fix every layout shift: content that jumps when fonts, images, or data arrive, buttons that move right before you click, and shifts after interaction, with a before/after video of each fix.
- **[interrupt-ui](./emil/interrupt-ui/SKILL.md)** — Interrupt every animation halfway and fix the ones that jump, restart, ignore clicks, or block the page.
- **[ui-research](./emil/ui-research/SKILL.md)** — Research a UI question before building: measure how the best products and components solve it, then turn that into one recommendation with exact values, or a handoff prompt.
- **[learn-taste](./emil/learn-taste/SKILL.md)** — Run at the end of a session to collect every design correction you made (including your own edits) and turn each one into a rule with its reason in `DESIGN.md`, so the next agent doesn't make the same mistake.
- **[ask-sonner](./emil/ask-sonner/SKILL.md)** — Guide to working with [Sonner](https://sonner.emilkowal.ski): setup, styling, recipes, and fixes for the most common issues.
- **[ask-emil](./emil/ask-emil/SKILL.md)** — Not sure which UI/animation skill to use? Describe your situation and it points you to the right skill or sequence of them, from idea to shipped.
- **[animate](./emil/animate/SKILL.md)** — Builds a web animation from scratch while choosing the correct curve, duration, properties, and so on.
- **[animate-expo](./emil/animate-expo/SKILL.md)** — The same animation bar for React Native and Expo: gestures, sheets, haptics, screen transitions, and keeping motion off the JS thread.
- **[choreograph](./emil/choreograph/SKILL.md)** — Coordinate several elements that animate together: what leads, what follows, what runs in parallel, and what shouldn't move at all.
- **[gestures](./emil/gestures/SKILL.md)** — Build drag, swipe, and sheet interactions that track the finger 1:1, carry the speed of the release, and can be caught mid-animation.
- **[animation-performance](./emil/animation-performance/SKILL.md)** — Fix animations that drop frames, covering subtle issues that most agents miss.
- **[animation-vocabulary](./emil/animation-vocabulary/SKILL.md)** — Get better animations from an AI by telling it exactly what you want using the right motion terms.
- **[review-animations](./emil/review-animations/SKILL.md)** — Review your animations in a strict way against craft rules.
- **[improve-animations](./emil/improve-animations/SKILL.md)** — Audit all the animations in your codebase and get prioritized, self-contained plans that any agent can execute.
- **[find-animation-opportunities](./emil/find-animation-opportunities/SKILL.md)** — Search your UI for places that would genuinely benefit from motion, while also telling you what not to animate.
- **[remove-animations](./emil/remove-animations/SKILL.md)** — The opposite of finding opportunities: remove animations your app doesn't need (motion on keyboard shortcuts, fade-ins on every section, delay on every tooltip in a group).

## Planning & Engineering

- **[grill-me](./mattpocock/grill-me/SKILL.md)** — Get relentlessly interviewed about a plan or design until every branch of the design tree is resolved. *(User-invoked)*
- **[grill-with-docs](./mattpocock/grill-with-docs/SKILL.md)** — Grilling session that also builds your project's domain model, sharpening terminology and updating `GLOSSARY.md` and ADRs inline. *(User-invoked)*
- **[grilling](./mattpocock/grilling/SKILL.md)** — Reusable interview primitive behind `grill-me`, `grill-with-docs`, `triage`, `wayfinder`, and `improve-codebase-architecture`: interview the user relentlessly until every branch of a design tree is resolved. *(Model-invoked)*
- **[to-spec](./mattpocock/to-spec/SKILL.md)** — Turn the current conversation into a spec and publish it to the issue tracker. No interview — synthesizes what you've already discussed. *(User-invoked)*
- **[to-tickets](./mattpocock/to-tickets/SKILL.md)** — Break any plan, spec, or conversation into tracer-bullet tickets, each declaring its blocking edges, written as text in a local file or as native blocking links on a real tracker. *(User-invoked)*
- **[wayfinder](./mattpocock/wayfinder/SKILL.md)** — Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on the issue tracker, and resolve them one at a time until the way to the destination is clear. *(User-invoked)*
- **[loop-me](./mattpocock/loop-me/SKILL.md)** — Grill you about specs for the workflows you want to build, within this workspace.
- **[to-questionnaire](./mattpocock/to-questionnaire/SKILL.md)** — Turn a decision you can't answer alone into a Markdown questionnaire for the one person who can, filled in async or together over a meeting. Grills you about the send (who it's for, what you need back), not the subject. *(User-invoked)*
- **[triage](./mattpocock/triage/SKILL.md)** — Move issues through a state machine of triage roles. *(User-invoked)*
- **[codebase-design](./mattpocock/codebase-design/SKILL.md)** — Shared discipline and vocabulary for designing deep modules: a lot of behaviour behind a small interface, placed at a clean seam, testable through that interface. *(Model-invoked)*
- **[domain-modeling](./mattpocock/domain-modeling/SKILL.md)** — Actively build and sharpen a project's domain model: challenge terms against the glossary, stress-test with edge-case scenarios, and update `GLOSSARY.md` and ADRs inline. *(Model-invoked)*
- **[improve-codebase-architecture](./mattpocock/improve-codebase-architecture/SKILL.md)** — Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick. *(User-invoked)*
- **[prototype](./mattpocock/prototype/SKILL.md)** — Build a throwaway prototype to answer a design question: either a single shareable HTML file for state/logic questions, or several radically different UI variations toggleable from one route. *(Model-invoked)*
- **[tdd](./mattpocock/tdd/SKILL.md)** — Test-driven development with a red-green-refactor loop. Builds features or fixes bugs one vertical slice at a time. *(Model-invoked)*
- **[implement](./mattpocock/implement/SKILL.md)** — Build the work described by a spec or set of tickets, driving `/tdd` at pre-agreed seams and closing out with `/code-review` before committing. *(User-invoked)*
- **[implement-spec](./mattpocock/implement-spec/SKILL.md)** — Implement a whole spec on one integration branch. Works the tickets as a task graph, running implementer subagents across the ready frontier for maximum concurrency, then closes out with `/code-review`. *(User-invoked)*
- **[diagnosing-bugs](./mattpocock/diagnosing-bugs/SKILL.md)** — Disciplined diagnosis loop for hard bugs and performance regressions: build a feedback loop that goes red on this bug → minimise → hypothesise → instrument → fix → regression-test. *(Model-invoked)*
- **[write-swift](./emil/write-swift/SKILL.md)** — Write modern Swift well: modeling with value types, Swift 6 data-race safety and approachable concurrency (`@concurrent`, main-actor-by-default, actors, task groups), protocols and generics (`some` vs `any`), API design, performance and ARC, Swift Testing, and macros.
- **[perfect-docs](./mattpocock/perfect-docs/SKILL.md)** — The target state for a library's docs site (quick starts, Learn, Guides, Reference), with one home per fact, examples checked against the source, and every export covered. For writing, restructuring, or auditing docs. *(Model-invoked)*
- **[software-factory](./mattpocock/software-factory/SKILL.md)** — Shared language for designing a software factory: the tasks it runs and the services it plugs into. *(User-invoked)*
- **[migrate-to-shoehorn](./mattpocock/migrate-to-shoehorn/SKILL.md)** — Migrate test files from `as` type assertions to `@total-typescript/shoehorn`.
- **[architect](./pstack/architect/SKILL.md)** — Before writing code, sketch two shapes for a change (types, signatures, module boundaries) and pick the one where each piece of state has one owner and callers need to know least. *(Model-invoked)*
- **[why](./pstack/why/SKILL.md)** — Answer "why is it built this way" from the commits and PR discussions behind it, citing the authors and marking guesses as guesses. *(Model-invoked)*
- **[how](./pstack/how/SKILL.md)** — Answer "how does X work" with one read-only subagent that explores the code and writes an explanation a senior engineer new to the area could work from. *(Model-invoked)*
- **[typescript-best-practices](./pstack/typescript-best-practices/SKILL.md)** — TypeScript rules: discriminated unions, branded IDs, no `as` casts, `satisfies`, exhaustive switches, and parsing outside data at the boundary. Loads for `.ts` and `.tsx` files. Uses `principle-type-system-discipline` and `principle-boundary-discipline`. *(Model-invoked)*
- **[principle-type-system-discipline](./pstack/principle-type-system-discipline/SKILL.md)** — Make the compiler reject impossible states, mixed-up primitives, and unhandled variants. *(Model-invoked)*
- **[principle-boundary-discipline](./pstack/principle-boundary-discipline/SKILL.md)** — Validate where data enters (CLI, config, network, APIs), trust types inside, and keep business logic in pure functions. *(Model-invoked)*
- **[principle-fix-root-causes](./pstack/principle-fix-root-causes/SKILL.md)** — Fix the first place the system went wrong, not the place the symptom showed up. *(Model-invoked)*
- **[principle-redesign-from-first-principles](./pstack/principle-redesign-from-first-principles/SKILL.md)** — Fold a new requirement in as if it had been there from the start, instead of bolting it on. *(Model-invoked)*

## Code Review & PRs

- **[code-review](./mattpocock/code-review/SKILL.md)** — Two-axis review of the diff since a fixed point: **Standards** (coding standards + Fowler smell baseline) and **Spec** (faithful implementation of the originating issue/spec), run as parallel subagents so neither pollutes the other. *(Model-invoked)*
- **[council](./tstack/council/SKILL.md)** *(say: "council")* — Gets review from three models from different providers, and loops until they agree.
- **[sol-loop](./tstack/sol-loop/SKILL.md)** *(say: "sol loop")* — Reviews a change with GPT Sol in a loop until both agents agree.
- **[pr](./mattpocock/pr/SKILL.md)** — The shape a PR body should take: a summary as the smallest visual that makes the change clear, before/after evidence that it works, and a merge-danger call (one-way or two-way door, plus blast radius). *(Model-invoked)*
- **[file-pr](./tstack/file-pr/SKILL.md)** *(say: "file a PR")* — Files a short PR that leads with the problem, not an inventory of changes. Uses `leaving-pr-comments`.
- **[babysit-pr](./tstack/babysit-pr/SKILL.md)** *(say: "babysit")* — Watches a PR through CI and review bots, and fixes the real findings. Uses `leaving-pr-comments`; requires `gh` and `python3`.
- **[leaving-pr-comments](./tstack/leaving-pr-comments/SKILL.md)** *(automatic)* — Formats comments that an agent posts on your behalf.
- **[modernize](./tstack/modernize/SKILL.md)** *(say: "modernize")* — Rebases an old PR and decides if it should still exist. Uses `leaving-pr-comments`.
- **[catch-up](./tstack/catch-up/SKILL.md)** *(say: "catch up")* — Gets you back into an old thread: drops and cleans up obsolete work, or modernizes it and summarizes where it stands. Uses `leaving-pr-comments`.
- **[takeover](./tstack/takeover/SKILL.md)** *(say: "take over")* — Finishes someone else's PR, branch, or agent thread, and keeps their credit. Uses `modernize`, `file-pr`, `babysit-pr`, and `leaving-pr-comments`.
- **[full-send](./tstack/full-send/SKILL.md)** *(say: "full send")* — Takes a change to a merged PR with nobody watching: proves it, reviews it, files it, babysits it, merges it. Uses `babysit-pr`.
- **[full-stop](./tstack/full-stop/SKILL.md)** *(say: "full stop")* — Same as `full-send`, but stops when the PR is ready for you to merge.
- **[no-comments](./pstack/no-comments/SKILL.md)** — Runs the Comment Sicko agent on a diff to strip narration, commented-out code, and workaround excuses, then fixes the code those comments were excusing. Uses `why`, `architect`, `principle-fix-root-causes`, and `principle-redesign-from-first-principles`. *(User-invoked)*

## Verification

- **[create-verification-skill](./pstack/create-verification-skill/SKILL.md)** — Generate a project skill that launches your app and drives it like a user (browser, CLI, or API) to prove features work, with a feature map of one file per feature. *(User-invoked)*
- **[maintain-verification-skill](./pstack/maintain-verification-skill/SKILL.md)** — Check that feature map against the current app: one source reader per feature, one live pass that drives every feature, and at most one PR of proven fixes. *(User-invoked)*
- **[create-formal-verification-skill](./pstack/create-formal-verification-skill/SKILL.md)** — Formally verify the riskiest promise in the code (races, retries, state machines, parsers) with a model checker or prover, and leave a project skill that reruns the check. *(User-invoked)*
- **[maintain-formal-verification-skill](./pstack/maintain-formal-verification-skill/SKILL.md)** — After code changes, bring the formal model back in line with the code, rerun it, and say whether each failure is a stale model or a real bug. *(User-invoked)*

## Writing

- **[avoid-ai-writing](./no-ai-slop-writing/avoid-ai-writing/SKILL.md)** — Audit and rewrite English prose to remove AI writing patterns ("AI-isms"). Supports **Rewrite** (default, up to two passes via `--iterate 1|2`), **Detect** (flag only, grouped by `P0`/`P1`/`P2`), and **Edit** (targeted in-place edits), plus optional voice profiles (`casual` / `professional` / `technical` / `warm` / `blunt`).
- **[no-ai-slop](./no-ai-slop-writing/no-ai-slop/SKILL.md)** — Remove 20+ patterns of AI slop (binary contrasts, throat-clearing openers, faux-insight setups, dramatic fragments, importance puffery, etc.) without flattening your personal voice. Use `/no-ai-slop (your writing)` to edit, `/no-ai-slop is this slop? (your writing)` to detect, or ask it to draft satire slop.
- **[unslop](./pstack/unslop/SKILL.md)** — pstack's numbered rules for plain technical prose. `teach-code` writes through it. *(Model-invoked)*
- **[writing-for-agents](./mattpocock/writing-for-agents/SKILL.md)** — Writing documents for agents: skills, `AGENTS.md`/`CLAUDE.md`, and any doc an agent reaches by a pointer. *(Model-invoked)*
- **[writing-fragments](./mattpocock/writing-fragments/SKILL.md)** — Writing, explore: mine raw fragments with no structure yet.
- **[writing-beats](./mattpocock/writing-beats/SKILL.md)** — Writing, exploit: assemble raw material into a journey of beats, grounding each term before a beat leans on it.
- **[writing-shape](./mattpocock/writing-shape/SKILL.md)** — Writing, exploit: shape raw material into an article, paragraph by paragraph.

## Job Applications

- **[resume](./jobstack/resume/SKILL.md)** — Create, check, or tailor a resume or CV from a fact inventory you own. A standard-library script renders a single-column DOCX and PDF and checks parsing, every claim against your facts, wording that reads as AI, and coverage of a posting's requirements. *(Model-invoked)*
- **[cover-letter](./jobstack/cover-letter/SKILL.md)** — Write a cover letter from your inventory, the posting, and your own reasons for applying, then render and check it with the resume script. *(Model-invoked)*

## Workflow & Tooling

- **[swarm](./dstack/swarm/SKILL.md)** *(say: "swarm")* — Build a big batch of tickets in one parallel push: an orchestrator, cluster leads and cheap workers in isolated worktrees, one full check at the end, and an optional review loop with a churn guard.
- **[fan-out](./pstack/fan-out/SKILL.md)** — pstack's `swarm`, renamed: send N workers in parallel over slices of a job or as a race, then return one report with a result table and gaps. Runs workers on other providers through `delegate_task` in T3 Code. *(User-invoked)*
- **[ask-matt](./mattpocock/ask-matt/SKILL.md)** — Ask which engineering/productivity skill or flow fits your situation. A router over the user-invoked skills. *(User-invoked)*
- **[find-skills](./vercel-labs/find-skills/SKILL.md)** — Helps discover and install agent skills from [skills.sh](https://skills.sh) using the `npx skills` CLI (`find`, `add`, `update`) when looking for tools, templates, or workflows to extend agent capabilities.
- **[ea](./mattpocock/ea/SKILL.md)** — An executive assistant you hand anything to. It remembers what it learns, so you never manage its context. *(User-invoked)*
- **[handoff](./mattpocock/handoff/SKILL.md)** — Compact the current conversation into a handoff document so another agent can continue the work. *(User-invoked)*
- **[claude-handoff](./mattpocock/claude-handoff/SKILL.md)** — Hand the current conversation off to a fresh background agent that picks up the work immediately.
- **[retro](./mattpocock/retro/SKILL.md)** — Suggest improvements to the coding agent's environment (navigation, automated checks, coding standards, steering files, tooling) after a session, most severe first. *(User-invoked)*
- **[research](./mattpocock/research/SKILL.md)** — Investigate a question against high-trust primary sources and capture the findings as a cited Markdown file in the repo, run as a background agent. *(Model-invoked)*
- **[teach](./mattpocock/teach/SKILL.md)** — Teach the user a new skill or concept over multiple sessions, using the current directory as a stateful teaching workspace. *(User-invoked)*
- **[teach-code](./pstack/teach-code/SKILL.md)** — pstack's `teach`, renamed: runs `how` and `why`, then explains a change or subsystem in plain words, building the picture one diagram at a time. *(User-invoked)*
- **[wait-what](./mattpocock/wait-what/SKILL.md)** — Fire this the moment a message doesn't land. The agent re-pitches it with the context you're missing, in plain English, using your `GLOSSARY.md` vocabulary. *(User-invoked)*
- **[1password-cli](./dstack/1password-cli/SKILL.md)** — Drive the 1Password CLI (`op`) without putting secret values into output: read, use, create, rotate, and share secrets via `op://` references, and manage items, documents, vaults, users, groups, service accounts, Connect servers, and SSH keys.
- **[agent-desktop](./vercel-labs/agent-desktop/SKILL.md)** — Computer use for AI agents: see and operate desktop apps on macOS, Windows, and Linux through the OS accessibility tree without screenshots or pixel matching (`snapshot` → act on `@ref` → observe again to verify; headless by default, `--headed` for physical input, `--stdin` for piped text).
- **[setup-matt-pocock-skills](./mattpocock/setup-matt-pocock-skills/SKILL.md)** — Configure a repo for the engineering skills (issue tracker, triage labels, domain doc layout). Run once per repo before using the other engineering skills. *(User-invoked)*
- **[setup-ts-deep-modules](./mattpocock/setup-ts-deep-modules/SKILL.md)** — Wire `dependency-cruiser` into a TypeScript repo so each package is a deep module, with implementation hidden in subfolders and reachable only through its entry-point files. *(User-invoked)*
- **[git-guardrails-claude-code](./mattpocock/git-guardrails-claude-code/SKILL.md)** — Set up Claude Code hooks to block dangerous git commands (`push`, `reset --hard`, `clean`, `branch -D`, etc.) before they execute.
- **[wizard](./mattpocock/wizard/SKILL.md)** — Generate an interactive bash wizard that walks a human through steps only they can perform: provisioning infrastructure, setting up credentials or CI secrets, walking a third-party dashboard, or running a one-off migration or cutover. *(Model-invoked)*
- **[scaffold-exercises](./mattpocock/scaffold-exercises/SKILL.md)** — Create exercise directory structures with sections, problems, solutions, and explainers that pass linting.
