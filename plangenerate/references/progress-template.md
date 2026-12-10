# PROGRESS: {{project name}}

Plan: [plan.md](plan.md). Tick a phase only when every one of its "done when" checks passes. Tick individual tasks in plan.md as they are completed.

**Session rules:** at the start of any session, read the files in `Plan/` before doing anything. Before any phase, ask whether to run one phase or a range (never the whole plan in one go). After every session or meaningful change, log it below. When scope changes, update plan.md and its decisions table.

## Phase checklist

<!-- Same numbers and titles as plan.md. Add "(in progress)" or "(BLOCKED: reason)" after a title when it applies. -->

- [ ] Phase 1: {{title}}
- [ ] Phase 2: {{title}}

## Current state / Next step

**Current state ({{YYYY-MM-DD}}):**
- {{what exists and works now. Rewrite this each session so it stays true}}

**Next step:** {{one sentence}}

**Known issues:**
- {{issue, or "none"}}

## Session log

One log, newest at the top. Copy this for each session; keep entries short and factual.

```markdown
### Session YYYY-MM-DD: Phase N: <title>   (or "<topic> (no phase)")
- **Status:** complete | partial (stopped at task "<task>")
- **Done:** <2-4 lines>
- **Commands run → result:** `<command>` → <pass/fail and key numbers>
- **Checks:** <each "done when" check → pass/fail>
- **Decisions / deviations:** <none, or the D-numbers added to plan.md>
- **Commit:** <hash or message, or none>
- **Exact next step:** <one sentence>
```

### Session {{YYYY-MM-DD}}: Planning (no phase)
- **Status:** complete.
- **Done:** {{what was read, researched and written}}
- **Commit:** none (planning only).
- **Exact next step:** {{user reviews the plan and answers open questions, then "build phase 1"}}
