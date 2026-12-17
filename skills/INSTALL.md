# Install the upstream skills

These commands install each author's original skills from their own repo, not the copies in this folder. They come from each repo's README (checked 2026-12-01). The `skills` CLI (`npx skills`) also works for repos whose README doesn't mention it, because it accepts any public GitHub repo.

`dstack/` and `jobstack/` hold my own skills, which have no upstream repo. To use one, symlink its folder into your agent's skills folder (see the root [README](../README.md#install-a-skill)).

Every `npx skills add` command below takes `--skill <name>` to install a single skill, `-a <agent>` to choose the agent, and `--global` to install for every project.

## mattpocock/ — [mattpocock/skills](https://github.com/mattpocock/skills)

```bash
npx skills@latest add mattpocock/skills
```

When the installer asks which skills to take, include `setup-matt-pocock-skills`. To update, run `npx skills@latest update`.

Plugin installs:

```bash
claude plugin install mattpocock-skills@claude-plugins-official   # Claude Code
codex plugin marketplace add mattpocock/skills                    # Codex
```

## emil/ — [emilkowalski/skills](https://github.com/emilkowalski/skills)

```bash
npx skills@latest add emilkowalski/skills
```

Claude Code plugin:

```
/plugin marketplace add emilkowalski/skills
/plugin install emil@emilkowalski
```

## tstack/ — [t3dotgg/tstack](https://github.com/t3dotgg/tstack)

The README gives no `npx` command. It clones the repo and copies the skills folder:

```bash
git clone https://github.com/t3dotgg/tstack
cp -R tstack/skills/* ~/.claude/skills/   # Claude Code
cp -R tstack/skills/* ~/.codex/skills/    # Codex
```

The `skills` CLI should also work: `npx skills add t3dotgg/tstack`. Some of these skills call others: `full-send` and `full-stop` use `babysit-pr`, `catch-up` uses `leaving-pr-comments`, and `takeover` uses `modernize`, `file-pr`, `babysit-pr` and `leaving-pr-comments`. Install those along with them.

## pstack/ — [cursor/plugins](https://github.com/cursor/plugins/tree/main/pstack)

Upstream installs all of pstack (about 60 skills and two agents), not only the 16 customized here.

Cursor:

```
/add-plugin pstack
```

Claude Code:

```
/plugin marketplace add cursor/plugins
/plugin install pstack@cursor-plugins
```

Two community ports also install all of it: [michael-denyer/pstack-claude](https://github.com/michael-denyer/pstack-claude) for Claude Code, Codex, and other agents, and [chhoumann/t3-pstack](https://github.com/chhoumann/t3-pstack), which works only inside T3 Code. To use only the copies here, symlink each `skills/pstack/` folder (see the root [README](../README.md#install-a-skill)). `no-comments` carries its agent as `comment-sicko.md`, so there is no separate agent to install.

## no-ai-slop-writing/

### no-ai-slop — [petergyang/no-ai-slop](https://github.com/petergyang/no-ai-slop)

```bash
npx skills add petergyang/no-ai-slop --skill no-ai-slop --global --yes
```

### avoid-ai-writing — [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing)

The README gives no `npx skills` command. It uses a Claude Code plugin:

```
/plugin marketplace add conorbronsdon/avoid-ai-writing
/plugin install avoid-ai-writing@conorbronsdon-skills
```

For OpenClaw, use `npx clawhub install avoid-ai-writing`. The `skills` CLI should also work: `npx skills add conorbronsdon/avoid-ai-writing --skill avoid-ai-writing`.

## vercel-labs/

### agent-desktop — [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop)

```bash
npx skills add https://github.com/vercel-labs/agent-desktop --skill agent-desktop
```

### find-skills — [vercel-labs/skills](https://github.com/vercel-labs/skills)

`find-skills` is the skill for the `skills` CLI itself:

```bash
npx skills add vercel-labs/skills --skill find-skills
```

## anthropics/ — [anthropics/skills](https://github.com/anthropics/skills)

The README gives no `npx` command. In Claude Code, use the plugin marketplace (`frontend-design` is in `example-skills`):

```
/plugin marketplace add anthropics/skills
/plugin install example-skills@anthropic-agent-skills
```

The `skills` CLI should also work: `npx skills add anthropics/skills --skill frontend-design`.
