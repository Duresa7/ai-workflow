# Wave plan template

Show this to the owner and wait for the go. Replace each `<placeholder>`.

---

# Bulk wave: `<scope, e.g. milestones M3 and M6>`

**Routing file:** `<path>`. **Base:** `<main branch>` at `<SHA>`.

## Not in this wave

| Issue | Why |
|---|---|
| `<#n>` | `<done already / blocked by ... / needs the owner>` |

## Lanes

| # | Lane | Issues | Writer role | Model | Planner? | Reviewer | Council? | Waits on |
|---|---|---|---|---|---|---|---|---|
| 1 | `<name>` | `<#a #b>` | `<self-planning / plan-following>` | `<model>` | `<yes: model / no>` | `<model, other family>` | `<yes / no>` | `<- / lane 3's PR / landing>` |

## Order

- `<lane x's second step waits on its first>`
- `<lane y stacks on lane z's branch>`
- `<tail steps after landing>`

## Review and council

- **One combined review** once every pull request is up or blocked.
- **One combined council** for: `<the pull requests in scope>`. Seats: `<three providers>`.

## Owner calls needed

- `<anything the plan can't settle on its own>`
