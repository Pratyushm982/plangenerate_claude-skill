# PLAN: {{project name}}

{{one or two lines: what it is, platform}}
Planning date: {{YYYY-MM-DD}}. Companion files: [brief.md](brief.md), [structure.md](structure.md), [progress.md](progress.md), [../CLAUDE.md](../CLAUDE.md).

**Session rules**
1. **Read first:** read the files in `Plan/` before doing anything.
2. **Phase gate:** before any phase, ask whether to run one phase or a range (for example "1-4"). Never run the whole plan in one go.
3. **Logging:** after every session or meaningful change, add a dated entry in progress.md and update its checklist and current state.
4. **Plan changes:** when scope changes, update this file and add the decision to the decisions table.

**Next phase:** the lowest unchecked phase in progress.md that is not BLOCKED and whose prerequisites are complete.

<!-- Remove sections that do not apply (audit, feature matrix, extras, contracts) and renumber. Remove these comments. -->

## 1. Overview

{{what it does and for whom}}

**Goals**
- {{goal}}

**Non-goals**
- {{non-goal}}

**Done means:** {{how we know the first version is finished}}

## 2. Viability verdict: {{go | go with changes | no-go}}

{{why, in a few lines. For "go with changes", list the changes. For "no-go", say what would make it viable and ask before planning further}}

## 3. Audit of the existing code

<!-- Only when the user asked for an audit and code exists. -->

| Path | Real role |
|---|---|
| {{path}} | {{what it does}} |

- **Working:** {{...}}
- **Broken or slow:** {{... [seen by reading | confirmed by running | estimate]}}
- **Keep, port or delete:** {{...}}

## 4. Research summary

<!-- Short. Long findings go in research.md and are linked here. -->

| Finding | Source | Effect on the plan |
|---|---|---|
| {{finding, or "[unverified] ..."}} | {{link or "not stated"}} | {{...}} |

**Examples the user supplied**

<!-- Only when there are example images, files or links. -->

| Example | What the project needs for it | Phase |
|---|---|---|
| {{file or link}} | {{features or capabilities}} | {{N}} |

## 5. Feature matrix

Scope: **must** (first version) · **extra** (optional) · **add-on** (after v1) · **later** (backlog) · **no**.

| Feature | {{similar product}} | Ours | Phase |
|---|---|---|---|
| {{feature}} | {{yes / no / not stated}} | must | {{N}} |

## 6. Extras (optional, at most 4)

- {{idea beyond the brief, and why it is worth it}}

## 7. Architecture

### 7.1 Approach
{{main parts, how data flows, the hard problems and how they are solved}}

### 7.2 Tech stack

| Layer | Choice | Why | Alternatives rejected |
|---|---|---|---|
| {{layer}} | {{choice and version}} | {{reason}} | {{...}} |

### 7.3 Boundaries and contracts
{{what must not depend on what, and the main interfaces}}

### 7.4 Extending it
{{how to add the thing that will be added most often}}

## 8. Project structure

The full tree is in [structure.md](structure.md).

## 9. Setup requirements

- {{tools and versions, accounts, hardware}}

```
{{setup commands for the user's shell}}
```

## 10. Decisions

Add new rows; never rewrite old ones. A replaced decision is marked "replaced by D{{n}}".

| # | Date | Decision | Why |
|---|---|---|---|
| D1 | {{YYYY-MM-DD}} | {{choice}} | {{reason, and who asked for it}} |

## 11. Phases

**Conventions:** each phase fits in one sitting, leaves the project runnable and ends with its checks passing, including the checks of earlier phases.

### Phase 1: {{environment and repo baseline}}
- **Goal:** {{...}}
- **Prerequisites:** none.
- **Files:** {{files this phase may create or change}}
- **New deps:** {{name and version, or none}}
- **Tasks:**
  - [ ] {{task}}
- **Deliverables:** {{what exists afterwards}}
- **Done when:**
  - {{observable pass/fail check}}
- **Verify:**
  ```
  {{commands}}
  ```
- **Risks:** {{risk}} → {{mitigation}}

<!-- Repeat for each phase. Mark the one that completes v1. Add-ons: "ADD-ON, only when asked". Waiting work: "BLOCKED: waiting for ...". -->

### Later backlog (not scheduled)
- {{item}}

## 12. Project risks

| Risk | Impact | Mitigation |
|---|---|---|
| {{risk}} | {{impact}} | {{mitigation}} |

## 13. Open questions

**Answered** (recorded in section 10):
1. {{question: answer}}

**Still open:**
- {{question. Default if unanswered: ... Needed by Phase N}}
