# no-ai-slop-writing

Skills that clean AI patterns out of writing. `no-ai-slop` is Peter Yang's (templates in [`sources/petergyang/`](../../sources/petergyang)); `avoid-ai-writing` is Conor Bronsdon's (templates in [`sources/conorbronsdon/`](../../sources/conorbronsdon)).

- **[avoid-ai-writing](./avoid-ai-writing/SKILL.md)** — Audit and rewrite English prose to remove AI writing patterns ("AI-isms"). Supports **Rewrite** (default, up to two passes via `--iterate 1|2`), **Detect** (flag only, grouped by `P0`/`P1`/`P2`), and **Edit** (targeted in-place edits), plus optional voice profiles (`casual` / `professional` / `technical` / `warm` / `blunt`).
- **[no-ai-slop](./no-ai-slop/SKILL.md)** — Remove 20+ patterns of AI slop (binary contrasts, throat-clearing openers, faux-insight setups, dramatic fragments, importance puffery, etc.) without flattening your personal voice. Use `/no-ai-slop (your writing)` to edit, `/no-ai-slop is this slop? (your writing)` to detect, or ask it to draft satire slop.
