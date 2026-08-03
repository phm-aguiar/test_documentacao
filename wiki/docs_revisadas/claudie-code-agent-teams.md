# Claude Code — Agent Teams

> Canonical documentation for Claude Code v2.1.178+ on agent teams. Covers activation, display modes, task control, hooks, and architecture. Source: https://code.claude.com/docs/llms.txt (page "Orchestre equipes de sessões Claude Code").

## Feature Status

- **Experimental.** Disabled by default. Enable via `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` in `~/.claude/settings.json` or environment.
- Known limitations: session resumption with in-process teammates does not restore; task status can lag (teammates fail to mark `completed`); shutdown can be slow.
- As of v2.1.178: new flag `teammateMode` replaces the old system `TeamCreate/TeamDelete` (deprecated).

## When to Use (vs Subagents)

| Criterion | Subagents | Agent Teams |
| :--- | :--- | :--- |
| Context window | Own, isolated | Own, fully independent |
| Communication | Result returns to main | Teammates message each other directly |
| Coordination | Main manages everything | Shared task list, self-coordination |
| Best for | Focused tasks (result matters) | Complex work (requires discussion/collaboration) |
| Token cost | Lower (summary return) | Higher (each teammate = full Claude instance) |

**Use subagents when:** you want fast, focused workers that report back.
**Use teams when:** teammates need to share discoveries, challenge each other, and coordinate on their own.

## When It's Worth It

More effective when parallel exploration adds real value:
- **Research and review** (multiple teammates investigate different angles and challenge findings)
- **New modules or features** (each teammate owns a separate piece)
- **Debug with concurrent hypotheses** (test theories in parallel)
- **Coordination between layers** (frontend/backend/tests in parallel)

**Avoid for:** sequential tasks, edits to the same file, highly coupled work. Coordination overhead drains the benefit.

## Activation

`~/.claude/settings.json`:
```json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
  }
}
```

After activation, describe the task in natural language. Claude creates and coordinates on its own.

Example:
```
I'm designing a CLI tool that helps developers track TODO comments across
their codebase. Spawn three teammates to explore this from different angles:
one on UX, one on technical architecture, one playing devil's advocate.
```

## Display Modes

| Mode | Behavior | Requirement |
| :--- | :--- | :--- |
| **in-process** (default) | Teammates run in the main terminal; ↑/↓ arrows in panel → Enter to view | None |
| **split-panes** | Each teammate in its own pane; click to interact | tmux or iTerm2 |
| **auto** | Activates split-panes if already in tmux/iTerm2, otherwise in-process | detects terminal |
| **tmux** | Forces split-pane via tmux | `tmux` installed |
| **iterm2** | Forces native iTerm2 split-pane (v2.1.186+) | `it2` CLI + API Python |

Configure in `~/.claude/settings.json`:
```json
{ "teammateMode": "auto" }
```

Or per session: `claude --teammate-mode auto`.

> tmux limitations: traditionally better on macOS. Suggestion: `tmux -CC` in iTerm2.

## Specifying Teammates and Models

Claude decides the number based on the task, or you can be explicit:

```
Spawn 4 teammates to refactor these modules in parallel. Use Sonnet for
each teammate.
```

- Teammates **do not inherit** `/model` from the leader by default. Configure "Default teammate model" in `/config`.
- As of v2.1.186: they inherit effort level from the leader (`low|medium|high|xhigh|max`).

## Plan Approval by Teammate

For complex/risky tasks, require planning before implementation:

```
Spawn an architect teammate to refactor the authentication module.
Require plan approval before they make any changes.
```

- Teammate works in plan-only (read-only) mode until approved.
- Leader reviews, approves, or rejects with feedback.
- If rejected, teammate revises and resubmits.
- Leader makes autonomous decisions. Influence with criteria in the prompt: *"only approve plans with test coverage"*, *"reject plans that modify the database schema"*.

## Talking Directly to Teammates

Each teammate = a complete independent Claude Code session.

- **in-process**: ↑/↓ arrows select → Enter visualizes + types message. `x` interrupts selected. `Ctrl+T` toggles task list.
- **split-pane**: click on the pane to interact directly with the session.

## Assigning and Claiming Tasks

Shared task list coordinates the team. States: `pending`, `in_progress`, `completed`. Tasks can depend on others (pending with unresolved dependencies = blocked for claiming).

- **Leader assigns**: "give task X to teammate Y"
- **Auto-claim**: after finishing, picks up next unassigned and unlocked one alone
- Claiming uses **file locking** to avoid race condition when multiple teammates try to claim simultaneously.

## Shutting Down Teammates

```
Ask the researcher teammate to shut down
```

Leader sends shutdown request → teammate approves (graceful exit) or rejects with explanation. Shared directories are cleaned up automatically.

## Quality Gates with Hooks

- `TeammateIdle` — when teammate is about to go idle. Exit code 2 = feedback, keeps working.
- `TaskCreated` — when task is created. Exit code 2 = blocks creation, sends feedback.
- `TaskCompleted` — when task is about to be marked completed. Exit code 2 = blocks completion, sends feedback.

## Architecture

| Component | Role |
| :--- | :--- |
| **Team lead** | Main Claude Code session that generates and coordinates teammates |
| **Teammates** | Separate Claude Code instances, each on its assigned task |
| **Task list** | Shared list that teammates claim and complete |
| **Mailbox** | Messaging system between agents |

**Automatic coordination system:** Dependencies managed without manual intervention. When a teammate completes an unlocking task, dependent tasks become available.

**Local storage:**
- Team config: `~/.claude/teams/{team-name}/config.json`
- Task list: `~/.claude/tasks/{team-name}/`

Name derived from session: `session-<first-8-chars-of-id>`. Config dir removed at end of session. Task list persists.

> Team config contains runtime state (session IDs, tmux pane IDs). **Do not edit manually** — overwritten on next update. For reusable roles, use [[claude-skills#subagent-definitions|subagent definitions]].

## Subagent Definitions as Teammates

You can reference a type of subagent (scope: project, user, plugin, or CLI-defined) when generating a teammate:

```
Spawn a teammate using the security-reviewer agent type to audit the auth module.
```

- Teammate honors `tools` and `model` from this definition.
- Definition body is **appended** to the teammate's system prompt (not replaced).
- Coordination tools (`SendMessage`, task management) are **always available**, even if `tools` restricts others.

> `skills` and `mcpServers` fields in subagent **are not applied** when run as a teammate. Teammates load skills/MCP from project/user configs, same as a regular session.

## Permissions

- Teammates start with **leader's permissions.** `--dangerously-skip-permissions` propagates to all.
- After generation, can change individual modes, but **not by teammate at generation time**.

## Context and Communication

Each teammate has its own context window. At generation, loads project context (CLAUDE.md, MCP servers, skills) + leader's generation prompt. **Leader's conversation history is NOT transferred.**

How they share information:
- **Automatic message delivery** — recipients receive without polling
- **Idle notifications** — leader notified when teammate goes idle
- **Shared task list** — all see status, claim work
- **Named messaging system** — `SendMessage` to specific teammate

Leader assigns name at generation. Teammates can mention each other by name. For predictable names in later prompts, **tell the leader how to call each one in the generation instruction**.

## Token Cost

Teams scale linearly with number of active teammates (each = separate context window). Research/review/new features usually worth the cost. Routine tasks: single session is more economical.

## Examples of Use Cases

### Parallel Code Review (`grep -lE "PR.*review" .`)
```
Spawn three teammates to review PR #142:
- One focused on security implications
- One checking performance impact
- One validating test coverage
Have them each review and report findings.
```
Each reviewer applies a distinct filter. Leader synthesizes after all finish.

### Investigation with Concurrent Hypotheses
```
Users report the app exits after one message instead of staying connected.
Spawn 5 agent teammates to investigate different hypotheses. Have them talk to
each other to try to disprove each other's theories, like a scientific
debate. Update the findings doc with whatever consensus emerges.
```
Debate is the key mechanism. Sequential investigation suffers from anchoring; multiple adversarial investigators eliminate bias.

## Best Practices

- **Give enough context** — teammates do NOT inherit leader history. Include task details in generation prompt.
- **Appropriate team size** — 3 to 5 for most workflows. 5–6 tasks per teammate maintains productivity without excessive switching.
- **Well-sized tasks** — self-contained units with clear deliverable (function, test, review). Too small = overhead dominates. Too large = risk of rework.
- **Wait for teammates to finish** — leader sometimes implements instead of waiting. Corrective prompt: *"Wait for your teammates to complete their tasks before proceeding"*.
- **Start with research/review** — clear boundaries, no parallel implementation (less coordination).
- **Avoid file conflicts** — two teammates editing same file = overwrite. Divide by file domain.
- **Monitor and direct** — don't leave supervisorless for too long. Redirect before effort becomes wasted.

## Troubleshooting

### Teammates not appearing
- in-process: panel below the prompt. ↑/↓ arrows → Enter to view.
- Line that disappeared = hidden by idleness (not interrupted). Reappears in 30s or on sending a message.
- Check if `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` is set.
- Task complex enough? Claude decides if it's worth it.
- tmux: `which tmux`. iTerm2: `it2` CLI installed + API Python enabled.

### Many permission prompts
Pre-approve common operations in `/permissions` before generating a team to reduce interruptions.

### Teammates stopping on errors
Can stop instead of recovering. Solutions:
- Give additional instructions directly
- Generate a replacement teammate

### Leader shuts down before work complete
Tell it to continue. Or: *"Wait for your teammates to finish before proceeding"*.

### Orphaned tmux sessions
```bash
tmux ls
tmux kill-session -t <session-name>
```

## Current Limitations

- **No session resumption with in-process teammates** — `/resume`, `/rewind` do not restore. Can result in leader sending messages to non-existent teammates → tell it to generate new ones.
- **Task status can lag** — teammates sometimes fail to mark as completed, blocking dependents. Check manually or push the teammate.
- **Shutdown can be slow** — teammates finish called tool/in-progress before exiting.

## Related

- [[claude-skills]] — skills system (complementary; invocation structure and frontmatter)
- [[agent-view]] — UI for managing multiple sessions (`claude agents`)
- kanban-orchestrator — how orchestration works in the claude framework (direct analogy)
- latte-protocol — LATTE protocol for agent teams coordination