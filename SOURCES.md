# Sources

Where every skill in this repository comes from.

Templates under `sources/` are untouched copies of upstream skills, each pinned to one commit. `check.py` fails if a template file changes. When you customize a template, copy it into `skills/<name>/` or `profiles/<profile>/skills/<name>/` and list the copy in that template's **Customized as** cell. One template can have several customized versions, separated by commas.

Add a new template with `python sources.py add OWNER/REPO PATH`, then add its row here.

## Templates

### anthropics

| Template | Upstream | License | Commit | Customized as |
|---|---|---|---|---|
| [`sources/anthropics/frontend-design`](sources/anthropics/frontend-design/SKILL.md) | [anthropics/skills](https://github.com/anthropics/skills/tree/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/frontend-design) | Apache-2.0 | `e4bb5d9` | `skills/anthropics/frontend-design` |

### conorbronsdon

| Template | Upstream | License | Commit | Customized as |
|---|---|---|---|---|
| [`sources/conorbronsdon/avoid-ai-writing`](sources/conorbronsdon/avoid-ai-writing/SKILL.md) | [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing/tree/2da78ab971c3e2bb0080d38d9245e9cd7460e9ab/skills/avoid-ai-writing) | MIT | `2da78ab` | `skills/no-ai-slop-writing/avoid-ai-writing` |

### cursor

All of Lauren Tan's (poteto's) pstack, from the `pstack/` folder of `cursor/plugins`: every skill, both agents, the guide, and the automation pack (see [License files and extras](#license-files-and-extras)). `skills/pstack/` customizes only the skills in use; [`sources/cursor/README.md`](sources/cursor/README.md) explains every skill and what the copies change. The `no-comments` copy (and its `comment-sicko.md`) and the `maintain-formal-verification-skill` copy also take a few lines from [michael-denyer/pstack-claude](https://github.com/michael-denyer/pstack-claude/tree/dd13d7a8dd3fce3f477e57ecdd2e75775c8adbd4) at `dd13d7a`, MIT.

| Template | Upstream | License | Commit | Customized as |
|---|---|---|---|---|
| [`sources/cursor/architect`](sources/cursor/architect/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/architect) | MIT | `ecaecf2` | `skills/pstack/architect` |
| [`sources/cursor/arena`](sources/cursor/arena/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/arena) | MIT | `ecaecf2` | — |
| [`sources/cursor/automate-me`](sources/cursor/automate-me/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/automate-me) | MIT | `ecaecf2` | — |
| [`sources/cursor/benchmark-checklist`](sources/cursor/benchmark-checklist/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/benchmark-checklist) | MIT | `ecaecf2` | — |
| [`sources/cursor/blast-radius`](sources/cursor/blast-radius/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/blast-radius) | MIT | `ecaecf2` | — |
| [`sources/cursor/bro`](sources/cursor/bro/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/bro) | MIT | `ecaecf2` | — |
| [`sources/cursor/correct`](sources/cursor/correct/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/correct) | MIT | `ecaecf2` | — |
| [`sources/cursor/create-formal-verification-skill`](sources/cursor/create-formal-verification-skill/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/create-formal-verification-skill) | MIT | `ecaecf2` | `skills/pstack/create-formal-verification-skill` |
| [`sources/cursor/create-verification-skill`](sources/cursor/create-verification-skill/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/create-verification-skill) | MIT | `ecaecf2` | `skills/pstack/create-verification-skill` |
| [`sources/cursor/figure-it-out`](sources/cursor/figure-it-out/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/figure-it-out) | MIT | `ecaecf2` | — |
| [`sources/cursor/how`](sources/cursor/how/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/how) | MIT | `ecaecf2` | `skills/pstack/how` |
| [`sources/cursor/in-your-own-words`](sources/cursor/in-your-own-words/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/in-your-own-words) | MIT | `ecaecf2` | — |
| [`sources/cursor/interrogate`](sources/cursor/interrogate/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/interrogate) | MIT | `ecaecf2` | — |
| [`sources/cursor/ketchup`](sources/cursor/ketchup/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/ketchup) | MIT | `ecaecf2` | — |
| [`sources/cursor/ketchup-video`](sources/cursor/ketchup-video/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/ketchup-video) | MIT | `ecaecf2` | — |
| [`sources/cursor/maintain-formal-verification-skill`](sources/cursor/maintain-formal-verification-skill/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/maintain-formal-verification-skill) | MIT | `ecaecf2` | `skills/pstack/maintain-formal-verification-skill` |
| [`sources/cursor/maintain-verification-skill`](sources/cursor/maintain-verification-skill/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/maintain-verification-skill) | MIT | `ecaecf2` | `skills/pstack/maintain-verification-skill` |
| [`sources/cursor/make-bot-ui`](sources/cursor/make-bot-ui/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/make-bot-ui) | MIT | `ecaecf2` | — |
| [`sources/cursor/no-comments`](sources/cursor/no-comments/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/no-comments) | MIT | `ecaecf2` | `skills/pstack/no-comments` |
| [`sources/cursor/no-prose`](sources/cursor/no-prose/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/no-prose) | MIT | `ecaecf2` | — |
| [`sources/cursor/poteto-help`](sources/cursor/poteto-help/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/poteto-help) | MIT | `ecaecf2` | — |
| [`sources/cursor/poteto-mode`](sources/cursor/poteto-mode/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/poteto-mode) | MIT | `ecaecf2` | — |
| [`sources/cursor/principle-attack-the-premise`](sources/cursor/principle-attack-the-premise/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-attack-the-premise) | MIT | `ecaecf2` | — |
| [`sources/cursor/principle-boundary-discipline`](sources/cursor/principle-boundary-discipline/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-boundary-discipline) | MIT | `ecaecf2` | `skills/pstack/principle-boundary-discipline` |
| [`sources/cursor/principle-build-the-lever`](sources/cursor/principle-build-the-lever/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-build-the-lever) | MIT | `ecaecf2` | — |
| [`sources/cursor/principle-encode-lessons-in-structure`](sources/cursor/principle-encode-lessons-in-structure/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-encode-lessons-in-structure) | MIT | `ecaecf2` | — |
| [`sources/cursor/principle-exhaust-the-design-space`](sources/cursor/principle-exhaust-the-design-space/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-exhaust-the-design-space) | MIT | `ecaecf2` | — |
| [`sources/cursor/principle-experience-first`](sources/cursor/principle-experience-first/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-experience-first) | MIT | `ecaecf2` | — |
| [`sources/cursor/principle-explain-the-number`](sources/cursor/principle-explain-the-number/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-explain-the-number) | MIT | `ecaecf2` | — |
| [`sources/cursor/principle-fix-root-causes`](sources/cursor/principle-fix-root-causes/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-fix-root-causes) | MIT | `ecaecf2` | `skills/pstack/principle-fix-root-causes` |
| [`sources/cursor/principle-foundational-thinking`](sources/cursor/principle-foundational-thinking/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-foundational-thinking) | MIT | `ecaecf2` | — |
| [`sources/cursor/principle-guard-the-context-window`](sources/cursor/principle-guard-the-context-window/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-guard-the-context-window) | MIT | `ecaecf2` | — |
| [`sources/cursor/principle-laziness-protocol`](sources/cursor/principle-laziness-protocol/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-laziness-protocol) | MIT | `ecaecf2` | — |
| [`sources/cursor/principle-make-operations-idempotent`](sources/cursor/principle-make-operations-idempotent/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-make-operations-idempotent) | MIT | `ecaecf2` | — |
| [`sources/cursor/principle-migrate-callers-then-delete-legacy-apis`](sources/cursor/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-migrate-callers-then-delete-legacy-apis) | MIT | `ecaecf2` | — |
| [`sources/cursor/principle-minimize-reader-load`](sources/cursor/principle-minimize-reader-load/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-minimize-reader-load) | MIT | `ecaecf2` | — |
| [`sources/cursor/principle-model-the-domain`](sources/cursor/principle-model-the-domain/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-model-the-domain) | MIT | `ecaecf2` | — |
| [`sources/cursor/principle-never-block-on-the-human`](sources/cursor/principle-never-block-on-the-human/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-never-block-on-the-human) | MIT | `ecaecf2` | — |
| [`sources/cursor/principle-outcome-oriented-execution`](sources/cursor/principle-outcome-oriented-execution/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-outcome-oriented-execution) | MIT | `ecaecf2` | — |
| [`sources/cursor/principle-prove-it-works`](sources/cursor/principle-prove-it-works/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-prove-it-works) | MIT | `ecaecf2` | — |
| [`sources/cursor/principle-redesign-from-first-principles`](sources/cursor/principle-redesign-from-first-principles/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-redesign-from-first-principles) | MIT | `ecaecf2` | `skills/pstack/principle-redesign-from-first-principles` |
| [`sources/cursor/principle-separate-before-serializing-shared-state`](sources/cursor/principle-separate-before-serializing-shared-state/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-separate-before-serializing-shared-state) | MIT | `ecaecf2` | — |
| [`sources/cursor/principle-sequence-verifiable-units`](sources/cursor/principle-sequence-verifiable-units/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-sequence-verifiable-units) | MIT | `ecaecf2` | — |
| [`sources/cursor/principle-subtract-before-you-add`](sources/cursor/principle-subtract-before-you-add/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-subtract-before-you-add) | MIT | `ecaecf2` | — |
| [`sources/cursor/principle-test-behavior-not-implementation`](sources/cursor/principle-test-behavior-not-implementation/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-test-behavior-not-implementation) | MIT | `ecaecf2` | — |
| [`sources/cursor/principle-type-system-discipline`](sources/cursor/principle-type-system-discipline/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/principle-type-system-discipline) | MIT | `ecaecf2` | `skills/pstack/principle-type-system-discipline` |
| [`sources/cursor/recall`](sources/cursor/recall/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/recall) | MIT | `ecaecf2` | — |
| [`sources/cursor/reflect`](sources/cursor/reflect/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/reflect) | MIT | `ecaecf2` | — |
| [`sources/cursor/reframe`](sources/cursor/reframe/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/reframe) | MIT | `ecaecf2` | — |
| [`sources/cursor/setup-pstack`](sources/cursor/setup-pstack/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/setup-pstack) | MIT | `ecaecf2` | — |
| [`sources/cursor/sharpen`](sources/cursor/sharpen/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/sharpen) | MIT | `ecaecf2` | — |
| [`sources/cursor/show-me-your-work`](sources/cursor/show-me-your-work/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/show-me-your-work) | MIT | `ecaecf2` | — |
| [`sources/cursor/statechart`](sources/cursor/statechart/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/statechart) | MIT | `ecaecf2` | — |
| [`sources/cursor/swarm`](sources/cursor/swarm/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/swarm) | MIT | `ecaecf2` | `skills/pstack/fan-out` |
| [`sources/cursor/tdd`](sources/cursor/tdd/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/tdd) | MIT | `ecaecf2` | — |
| [`sources/cursor/teach`](sources/cursor/teach/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/teach) | MIT | `ecaecf2` | `skills/pstack/teach-code` |
| [`sources/cursor/technical-writing`](sources/cursor/technical-writing/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/technical-writing) | MIT | `ecaecf2` | — |
| [`sources/cursor/typescript-best-practices`](sources/cursor/typescript-best-practices/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/typescript-best-practices) | MIT | `ecaecf2` | `skills/pstack/typescript-best-practices` |
| [`sources/cursor/unslop`](sources/cursor/unslop/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/unslop) | MIT | `ecaecf2` | `skills/pstack/unslop` |
| [`sources/cursor/why`](sources/cursor/why/SKILL.md) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/skills/why) | MIT | `ecaecf2` | `skills/pstack/why` |

### emilkowalski

| Template | Upstream | License | Commit | Customized as |
|---|---|---|---|---|
| [`sources/emilkowalski/animate`](sources/emilkowalski/animate/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/animate) | MIT | `ea0f5d8` | `skills/emil/animate` |
| [`sources/emilkowalski/animate-expo`](sources/emilkowalski/animate-expo/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/animate-expo) | MIT | `ea0f5d8` | `skills/emil/animate-expo` |
| [`sources/emilkowalski/animation-performance`](sources/emilkowalski/animation-performance/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/animation-performance) | MIT | `ea0f5d8` | `skills/emil/animation-performance` |
| [`sources/emilkowalski/animation-vocabulary`](sources/emilkowalski/animation-vocabulary/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/animation-vocabulary) | MIT | `ea0f5d8` | `skills/emil/animation-vocabulary` |
| [`sources/emilkowalski/apple-design`](sources/emilkowalski/apple-design/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/apple-design) | MIT | `ea0f5d8` | `skills/emil/apple-design` |
| [`sources/emilkowalski/ask-emil`](sources/emilkowalski/ask-emil/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/ask-emil) | MIT | `ea0f5d8` | `skills/emil/ask-emil` |
| [`sources/emilkowalski/ask-sonner`](sources/emilkowalski/ask-sonner/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/ask-sonner) | MIT | `ea0f5d8` | `skills/emil/ask-sonner` |
| [`sources/emilkowalski/break-ui`](sources/emilkowalski/break-ui/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/break-ui) | MIT | `ea0f5d8` | `skills/emil/break-ui` |
| [`sources/emilkowalski/choreograph`](sources/emilkowalski/choreograph/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/choreograph) | MIT | `ea0f5d8` | `skills/emil/choreograph` |
| [`sources/emilkowalski/emil-design-eng`](sources/emilkowalski/emil-design-eng/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/emil-design-eng) | MIT | `ea0f5d8` | `skills/emil/emil-design-eng` |
| [`sources/emilkowalski/find-animation-opportunities`](sources/emilkowalski/find-animation-opportunities/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/find-animation-opportunities) | MIT | `ea0f5d8` | `skills/emil/find-animation-opportunities` |
| [`sources/emilkowalski/fix-layout-shift`](sources/emilkowalski/fix-layout-shift/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/fix-layout-shift) | MIT | `ea0f5d8` | `skills/emil/fix-layout-shift` |
| [`sources/emilkowalski/gestures`](sources/emilkowalski/gestures/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/gestures) | MIT | `ea0f5d8` | `skills/emil/gestures` |
| [`sources/emilkowalski/improve-animations`](sources/emilkowalski/improve-animations/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/improve-animations) | MIT | `ea0f5d8` | `skills/emil/improve-animations` |
| [`sources/emilkowalski/interrupt-ui`](sources/emilkowalski/interrupt-ui/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/interrupt-ui) | MIT | `ea0f5d8` | `skills/emil/interrupt-ui` |
| [`sources/emilkowalski/learn-taste`](sources/emilkowalski/learn-taste/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/learn-taste) | MIT | `ea0f5d8` | `skills/emil/learn-taste` |
| [`sources/emilkowalski/mobile-native`](sources/emilkowalski/mobile-native/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/mobile-native) | MIT | `ea0f5d8` | `skills/emil/mobile-native` |
| [`sources/emilkowalski/pick-ui-library`](sources/emilkowalski/pick-ui-library/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/pick-ui-library) | MIT | `ea0f5d8` | `skills/emil/pick-ui-library`, `profiles/gamedev/skills/pick-ui-library` |
| [`sources/emilkowalski/prototype`](sources/emilkowalski/prototype/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/prototype) | MIT | `ea0f5d8` | `skills/emil/ui-prototype`, `profiles/gamedev/skills/ui-prototype` |
| [`sources/emilkowalski/remove-animations`](sources/emilkowalski/remove-animations/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/remove-animations) | MIT | `ea0f5d8` | `skills/emil/remove-animations` |
| [`sources/emilkowalski/review-animations`](sources/emilkowalski/review-animations/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/review-animations) | MIT | `ea0f5d8` | `skills/emil/review-animations`, `profiles/gamedev/skills/review-animations` |
| [`sources/emilkowalski/ui-research`](sources/emilkowalski/ui-research/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/ui-research) | MIT | `ea0f5d8` | `skills/emil/ui-research` |
| [`sources/emilkowalski/write-swift`](sources/emilkowalski/write-swift/SKILL.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/ea0f5d899893ac08b4ca2e6d7742366844f86882/skills/write-swift) | MIT | `ea0f5d8` | `skills/emil/write-swift` |

### mattpocock

| Template | Upstream | License | Commit | Customized as |
|---|---|---|---|---|
| [`sources/mattpocock/ask-matt`](sources/mattpocock/ask-matt/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/ask-matt) | MIT | `61703f8` | `skills/mattpocock/ask-matt` |
| [`sources/mattpocock/claude-handoff`](sources/mattpocock/claude-handoff/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/in-progress/claude-handoff) | MIT | `61703f8` | `skills/mattpocock/claude-handoff` |
| [`sources/mattpocock/code-review`](sources/mattpocock/code-review/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/code-review) | MIT | `61703f8` | `skills/mattpocock/code-review` |
| [`sources/mattpocock/codebase-design`](sources/mattpocock/codebase-design/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/codebase-design) | MIT | `61703f8` | `skills/mattpocock/codebase-design` |
| [`sources/mattpocock/diagnosing-bugs`](sources/mattpocock/diagnosing-bugs/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/diagnosing-bugs) | MIT | `61703f8` | `skills/mattpocock/diagnosing-bugs` |
| [`sources/mattpocock/domain-modeling`](sources/mattpocock/domain-modeling/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/domain-modeling) | MIT | `61703f8` | `skills/mattpocock/domain-modeling` |
| [`sources/mattpocock/git-guardrails-claude-code`](sources/mattpocock/git-guardrails-claude-code/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/misc/git-guardrails-claude-code) | MIT | `61703f8` | `skills/mattpocock/git-guardrails-claude-code` |
| [`sources/mattpocock/grill-me`](sources/mattpocock/grill-me/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/productivity/grill-me) | MIT | `61703f8` | `skills/mattpocock/grill-me` |
| [`sources/mattpocock/grill-with-docs`](sources/mattpocock/grill-with-docs/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/grill-with-docs) | MIT | `61703f8` | `skills/mattpocock/grill-with-docs` |
| [`sources/mattpocock/grilling`](sources/mattpocock/grilling/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/productivity/grilling) | MIT | `61703f8` | `skills/mattpocock/grilling` |
| [`sources/mattpocock/handoff`](sources/mattpocock/handoff/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/productivity/handoff) | MIT | `61703f8` | `skills/mattpocock/handoff` |
| [`sources/mattpocock/implement`](sources/mattpocock/implement/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/implement) | MIT | `61703f8` | `skills/mattpocock/implement` |
| [`sources/mattpocock/implement-spec`](sources/mattpocock/implement-spec/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/implement-spec) | MIT | `61703f8` | `skills/mattpocock/implement-spec` |
| [`sources/mattpocock/improve-codebase-architecture`](sources/mattpocock/improve-codebase-architecture/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/improve-codebase-architecture) | MIT | `61703f8` | `skills/mattpocock/improve-codebase-architecture` |
| [`sources/mattpocock/loop-me`](sources/mattpocock/loop-me/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/in-progress/loop-me) | MIT | `61703f8` | `skills/mattpocock/loop-me` |
| [`sources/mattpocock/migrate-to-shoehorn`](sources/mattpocock/migrate-to-shoehorn/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/misc/migrate-to-shoehorn) | MIT | `61703f8` | `skills/mattpocock/migrate-to-shoehorn` |
| [`sources/mattpocock/prototype`](sources/mattpocock/prototype/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/prototype) | MIT | `61703f8` | `skills/mattpocock/prototype` |
| [`sources/mattpocock/research`](sources/mattpocock/research/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/research) | MIT | `61703f8` | `skills/mattpocock/research` |
| [`sources/mattpocock/retro`](sources/mattpocock/retro/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/retro) | MIT | `61703f8` | `skills/mattpocock/retro` |
| [`sources/mattpocock/scaffold-exercises`](sources/mattpocock/scaffold-exercises/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/misc/scaffold-exercises) | MIT | `61703f8` | `skills/mattpocock/scaffold-exercises` |
| [`sources/mattpocock/setup-matt-pocock-skills`](sources/mattpocock/setup-matt-pocock-skills/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/setup-matt-pocock-skills) | MIT | `61703f8` | `skills/mattpocock/setup-matt-pocock-skills` |
| [`sources/mattpocock/setup-pre-commit`](sources/mattpocock/setup-pre-commit/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/misc/setup-pre-commit) | MIT | `fe3b143` | — (removed upstream) |
| [`sources/mattpocock/setup-ts-deep-modules`](sources/mattpocock/setup-ts-deep-modules/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/in-progress/setup-ts-deep-modules) | MIT | `61703f8` | `skills/mattpocock/setup-ts-deep-modules` |
| [`sources/mattpocock/tdd`](sources/mattpocock/tdd/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/tdd) | MIT | `61703f8` | `skills/mattpocock/tdd` |
| [`sources/mattpocock/teach`](sources/mattpocock/teach/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/productivity/teach) | MIT | `61703f8` | `skills/mattpocock/teach` |
| [`sources/mattpocock/to-questionnaire`](sources/mattpocock/to-questionnaire/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/productivity/to-questionnaire) | MIT | `61703f8` | `skills/mattpocock/to-questionnaire` |
| [`sources/mattpocock/to-spec`](sources/mattpocock/to-spec/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/to-spec) | MIT | `61703f8` | `skills/mattpocock/to-spec` |
| [`sources/mattpocock/to-tickets`](sources/mattpocock/to-tickets/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/to-tickets) | MIT | `61703f8` | `skills/mattpocock/to-tickets` |
| [`sources/mattpocock/triage`](sources/mattpocock/triage/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/triage) | MIT | `61703f8` | `skills/mattpocock/triage` |
| [`sources/mattpocock/wait-what`](sources/mattpocock/wait-what/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/productivity/wait-what) | MIT | `61703f8` | `skills/mattpocock/wait-what` |
| [`sources/mattpocock/wayfinder`](sources/mattpocock/wayfinder/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/wayfinder) | MIT | `61703f8` | `skills/mattpocock/wayfinder` |
| [`sources/mattpocock/wizard`](sources/mattpocock/wizard/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/wizard) | MIT | `61703f8` | `skills/mattpocock/wizard` |
| [`sources/mattpocock/writing-beats`](sources/mattpocock/writing-beats/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/in-progress/writing-beats) | MIT | `61703f8` | `skills/mattpocock/writing-beats` |
| [`sources/mattpocock/writing-for-agents`](sources/mattpocock/writing-for-agents/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/productivity/writing-for-agents) | MIT | `61703f8` | `skills/mattpocock/writing-for-agents` |
| [`sources/mattpocock/writing-fragments`](sources/mattpocock/writing-fragments/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/in-progress/writing-fragments) | MIT | `61703f8` | `skills/mattpocock/writing-fragments` |
| [`sources/mattpocock/writing-shape`](sources/mattpocock/writing-shape/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/in-progress/writing-shape) | MIT | `61703f8` | `skills/mattpocock/writing-shape` |
| [`sources/mattpocock/ea`](sources/mattpocock/ea/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/in-progress/ea) | MIT | `61703f8` | `skills/mattpocock/ea` |
| [`sources/mattpocock/perfect-docs`](sources/mattpocock/perfect-docs/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/in-progress/perfect-docs) | MIT | `61703f8` | `skills/mattpocock/perfect-docs` |
| [`sources/mattpocock/pr`](sources/mattpocock/pr/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/pr) | MIT | `61703f8` | `skills/mattpocock/pr` |
| [`sources/mattpocock/software-factory`](sources/mattpocock/software-factory/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/in-progress/software-factory) | MIT | `61703f8` | `skills/mattpocock/software-factory` |

### petergyang

| Template | Upstream | License | Commit | Customized as |
|---|---|---|---|---|
| [`sources/petergyang/no-ai-slop`](sources/petergyang/no-ai-slop/SKILL.md) | [petergyang/no-ai-slop](https://github.com/petergyang/no-ai-slop/tree/000650b156983f5159695b441477f4e63b25dc85/skills/no-ai-slop) | MIT | `000650b` | `skills/no-ai-slop-writing/no-ai-slop` |

### t3dotgg

| Template | Upstream | License | Commit | Customized as |
|---|---|---|---|---|
| [`sources/t3dotgg/babysit-pr`](sources/t3dotgg/babysit-pr/SKILL.md) | [t3dotgg/tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414/skills/babysit-pr) | MIT | `b4260d8` | `skills/tstack/babysit-pr` |
| [`sources/t3dotgg/council`](sources/t3dotgg/council/SKILL.md) | [t3dotgg/tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414/skills/council) | MIT | `b4260d8` | `skills/tstack/council`, `profiles/gamedev/skills/council` |
| [`sources/t3dotgg/file-pr`](sources/t3dotgg/file-pr/SKILL.md) | [t3dotgg/tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414/skills/file-pr) | MIT | `b4260d8` | `skills/tstack/file-pr` |
| [`sources/t3dotgg/full-send`](sources/t3dotgg/full-send/SKILL.md) | [t3dotgg/tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414/skills/full-send) | MIT | `b4260d8` | `skills/tstack/full-send`, `profiles/gamedev/skills/full-send` |
| [`sources/t3dotgg/full-stop`](sources/t3dotgg/full-stop/SKILL.md) | [t3dotgg/tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414/skills/full-stop) | MIT | `b4260d8` | `skills/tstack/full-stop`, `profiles/gamedev/skills/full-stop` |
| [`sources/t3dotgg/leaving-pr-comments`](sources/t3dotgg/leaving-pr-comments/SKILL.md) | [t3dotgg/tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414/skills/leaving-pr-comments) | MIT | `b4260d8` | `skills/tstack/leaving-pr-comments` |
| [`sources/t3dotgg/modernize`](sources/t3dotgg/modernize/SKILL.md) | [t3dotgg/tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414/skills/modernize) | MIT | `b4260d8` | `skills/tstack/modernize` |
| [`sources/t3dotgg/sol-loop`](sources/t3dotgg/sol-loop/SKILL.md) | [t3dotgg/tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414/skills/sol-loop) | MIT | `b4260d8` | `skills/tstack/sol-loop`, `profiles/gamedev/skills/sol-loop` |
| [`sources/t3dotgg/takeover`](sources/t3dotgg/takeover/SKILL.md) | [t3dotgg/tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414/skills/takeover) | MIT | `b4260d8` | `skills/tstack/takeover` |
| [`sources/t3dotgg/catch-up`](sources/t3dotgg/catch-up/SKILL.md) | [t3dotgg/tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414/skills/catch-up) | MIT | `b4260d8` | `skills/tstack/catch-up` |

### vercel-labs

| Template | Upstream | License | Commit | Customized as |
|---|---|---|---|---|
| [`sources/vercel-labs/agent-desktop`](sources/vercel-labs/agent-desktop/SKILL.md) | [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop/tree/5cea3a7d4a06193191602e34b11f61e2d70ddbd6/skills/agent-desktop) | Apache-2.0 | `5cea3a7` | `skills/vercel-labs/agent-desktop` |
| [`sources/vercel-labs/find-skills`](sources/vercel-labs/find-skills/SKILL.md) | [vercel-labs/skills](https://github.com/vercel-labs/skills/tree/97dc068369c333513f644050f39315cb745d73d4/skills/find-skills) | MIT | `97dc068` | `skills/vercel-labs/find-skills` |

## Your own skills

Skills written for this repository, not adapted from a template. Unfinished skills in `work-in-progress/` are listed here once they move to `skills/`.

| Skill | Origin |
|---|---|
| [`skills/dstack/1password-cli`](skills/dstack/1password-cli/SKILL.md) | Original, moved from tools-and-scripts |
| [`skills/dstack/swarm`](skills/dstack/swarm/SKILL.md) | Original |
| [`skills/jobstack/cover-letter`](skills/jobstack/cover-letter/SKILL.md) | Original, built in work-in-progress/jobstack |
| [`skills/jobstack/resume`](skills/jobstack/resume/SKILL.md) | Original, built in work-in-progress/jobstack |

## License files and extras

Each upstream repository's license is kept next to its templates as `sources/<owner>/LICENSE.<repo>`. `anthropics/skills` has no repository-wide license file; its `frontend-design` template carries its own `LICENSE.txt` (Apache-2.0). `cursor/plugins` has no repository-wide license either; `LICENSE.plugins` is pstack's own `pstack/LICENSE`.

| File | Upstream | Commit |
|---|---|---|
| [`sources/conorbronsdon/LICENSE.avoid-ai-writing`](sources/conorbronsdon/LICENSE.avoid-ai-writing) | [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing/blob/2da78ab971c3e2bb0080d38d9245e9cd7460e9ab/LICENSE) | `2da78ab` |
| [`sources/cursor/LICENSE.plugins`](sources/cursor/LICENSE.plugins) | [cursor/plugins](https://github.com/cursor/plugins/blob/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/LICENSE) | `ecaecf2` |
| [`sources/cursor/automations`](sources/cursor/automations) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/automations) | `ecaecf2` |
| [`sources/cursor/comment-sicko.md`](sources/cursor/comment-sicko.md) | [cursor/plugins](https://github.com/cursor/plugins/blob/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/agents/comment-sicko.md) | `ecaecf2` |
| [`sources/cursor/docs`](sources/cursor/docs) | [cursor/plugins](https://github.com/cursor/plugins/tree/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/docs) | `ecaecf2` |
| [`sources/cursor/poteto-agent.md`](sources/cursor/poteto-agent.md) | [cursor/plugins](https://github.com/cursor/plugins/blob/ecaecf2a4bcdf75d2e0ebfcd3a20dcdbcb2320a8/pstack/agents/poteto-agent.md) | `ecaecf2` |
| [`sources/emilkowalski/LICENSE.skills`](sources/emilkowalski/LICENSE.skills) | [emilkowalski/skills](https://github.com/emilkowalski/skills/blob/ea0f5d899893ac08b4ca2e6d7742366844f86882/LICENSE) | `ea0f5d8` |
| [`sources/emilkowalski/performance-cheatsheet.md`](sources/emilkowalski/performance-cheatsheet.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/blob/ea0f5d899893ac08b4ca2e6d7742366844f86882/performance-cheatsheet.md) | `ea0f5d8` |
| [`sources/emilkowalski/ui-cheatsheet.md`](sources/emilkowalski/ui-cheatsheet.md) | [emilkowalski/skills](https://github.com/emilkowalski/skills/blob/ea0f5d899893ac08b4ca2e6d7742366844f86882/ui-cheatsheet.md) | `ea0f5d8` |
| [`sources/mattpocock/LICENSE.skills`](sources/mattpocock/LICENSE.skills) | [mattpocock/skills](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/LICENSE) | `61703f8` |
| [`sources/michael-denyer/LICENSE.pstack-claude`](sources/michael-denyer/LICENSE.pstack-claude) | [michael-denyer/pstack-claude](https://github.com/michael-denyer/pstack-claude/blob/dd13d7a8dd3fce3f477e57ecdd2e75775c8adbd4/LICENSE) | `dd13d7a` |
| [`sources/petergyang/LICENSE.no-ai-slop`](sources/petergyang/LICENSE.no-ai-slop) | [petergyang/no-ai-slop](https://github.com/petergyang/no-ai-slop/blob/000650b156983f5159695b441477f4e63b25dc85/LICENSE) | `000650b` |
| [`sources/t3dotgg/LICENSE.tstack`](sources/t3dotgg/LICENSE.tstack) | [t3dotgg/tstack](https://github.com/t3dotgg/tstack/blob/b4260d887cf22bd26617cdf86847138577d46414/LICENSE) | `b4260d8` |
| [`sources/vercel-labs/LICENSE.agent-desktop`](sources/vercel-labs/LICENSE.agent-desktop) | [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop/blob/5cea3a7d4a06193191602e34b11f61e2d70ddbd6/LICENSE) | `5cea3a7` |
| [`sources/vercel-labs/LICENSE.skills`](sources/vercel-labs/LICENSE.skills) | [vercel-labs/skills](https://github.com/vercel-labs/skills/blob/97dc068369c333513f644050f39315cb745d73d4/LICENSE) | `97dc068` |
