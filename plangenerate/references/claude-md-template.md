# CLAUDE.md template

Write the block below to `CLAUDE.md` in the project root. It is loaded into every session, so keep it short: facts and rules, with detail left in `Plan/`. If a `CLAUDE.md` already exists, ask, then append the sections it lacks under a heading `## Planning protocol` without changing what is there.

```markdown
# CLAUDE.md

## Project
**{{name}}**: {{what it is, platform, what v1 covers and which phases that is}}.

{{reference products and what may and may not be taken from them; where example material lives}}

## Stack
- {{language, runtime, main libraries}}
- {{boundaries: what must never import what}}

## Key commands ({{shell}}, from the repo root)
{{setup, test, run and check commands in a code block; say from which phase each exists}}

## Docs
- [Plan/brief.md](Plan/brief.md): the original request and answers.
- [Plan/plan.md](Plan/plan.md): research, architecture, decisions, phases, risks.
- [Plan/structure.md](Plan/structure.md): folder layout.
- [Plan/progress.md](Plan/progress.md): phase checklist, current state and next step, session log.
- The next phase is the lowest unchecked phase in progress.md that isn't BLOCKED. Add-on phases start only when I ask.

## Git
- {{identity, attribution lines, what else is never committed, as the user chose}}
- Never stage, commit or push Plan/ or CLAUDE.md unless I ask for that. They stay in .gitignore.
- Never push by any means unless I tell you to. If I ask for the command instead, give it to me and don't run it.
- For changes outside a phase (fixes, new ideas): log them in Plan/progress.md, then ask me before committing.

## Session rules
- At the start of any session, read the files in Plan/ before doing anything.
- Before any phase, ask whether to run one phase or a range (for example "1-4"), unless I already said which. Never run the whole plan in one go.
- After every session or meaningful change, log it in Plan/progress.md and update the checklist and current state.
- When scope changes, update Plan/plan.md and add the decision to its decisions table.

## Build protocol
When I say "build phase N" or "build the next phase":
1. Read Plan/plan.md and Plan/progress.md. Confirm phase N's prerequisites are complete. If they aren't, stop and tell me.
2. Implement ONLY phase N's tasks. Do not start later phases or refactor files outside that phase's list.
3. Run the phase's verification commands and "done when" checks. Fix failures within scope. If a check still fails after 3 attempts, stop and report.
4. Update Plan/progress.md: tick the phase, record the commands and results, known issues and the exact next step. Tick its tasks in Plan/plan.md.
5. {{make one local git commit "Phase N: <summary>", do not push | leave committing to me}}
6. Stop, give a summary of 5 lines or fewer, and wait.
If a session has to end mid-phase: finish the current task, record exactly where you stopped, and stop cleanly.
Ask me BEFORE: adding a dependency not listed in the plan, deleting or moving existing files, changing a recorded decision, or pushing.

Multi-phase runs: for "build phases N to M", run the protocol for each phase in order (own checks, log entry and commit), stop after phase M, and stop early at the first phase that fails its checks.
```
