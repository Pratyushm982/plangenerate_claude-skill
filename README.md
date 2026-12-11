<h1 align="center">PlanGenerate</h1>

<h4 align="center">A <a href="https://code.claude.com/docs/en/skills">Claude Code skill</a> that researches and plans your project before any code is written.</h4>

<p align="center">
  <img src="https://img.shields.io/badge/Claude%20Code-skill-orange.svg" alt="Claude Code skill">
  <img src="https://img.shields.io/badge/run-%2Fplangenerate%20only-blue.svg" alt="Manual only">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green.svg" alt="License"></a>
</p>

<p align="center">
  <a href="#summary">Summary</a> •
  <a href="#key-features">Key Features</a> •
  <a href="#how-to-use">How To Use</a> •
  <a href="#what-it-creates">What It Creates</a> •
  <a href="#project-structure">Project Structure</a> •
  <a href="#license">License</a>
</p>

## Summary

Starting a project well usually means writing a long kickoff prompt: research this, plan it in phases,
track progress, don't code yet. PlanGenerate is that prompt as one command. Claude reads your idea and
your folder, asks a few questions, researches, writes a phased plan, and stops. Later sessions build
it one phase at a time.

## Key Features

* **Interview first** — 3 to 6 questions about users, scope, stack, constraints and what "done" means.
* **Researched, with sources** — viability, similar products, libraries and pitfalls; unchecked claims are marked `[unverified]`.
* **Honest verdict** — go, go with changes, or no-go.
* **Phases you can check** — each has tasks, deliverables, a pass/fail "done when" check and risks.
* **Remembers the context** — your own words, the folder tree, every decision and a dated session log.
* **Stays in control** — no code, installs or commits while planning; you choose which phases to build.
* **Your Git, your call** — choose who commits and whether Claude appears as co-author; nothing is pushed until you say so.
* **Sized to the project** — a small script gets a short plan.
* **Plan files stay private** — `Plan/` and `CLAUDE.md` are added to `.gitignore`, so they don't reach GitHub unless you decide to push them.
* **Resumes** — run it again to see where the project stands. Nothing is overwritten.
* **Manual only** — it runs only when you type `/plangenerate`; Claude never starts it on its own.

## How To Use

You'll need [Claude Code](https://code.claude.com/docs) with web search. Python 3.8+ is optional, for the self-check.

```bash
git clone https://github.com/Pratyushm982/plangenerate_claude-skill.git
cd plangenerate_claude-skill

# Windows (PowerShell)
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse plangenerate "$HOME\.claude\skills\plangenerate"

# Linux / macOS
mkdir -p ~/.claude/skills && cp -r plangenerate ~/.claude/skills/
```

To install it for one project only, copy the folder into that project's `.claude/skills/` instead.
If the command does not show up, run `/reload-skills` or start a new session.

To update an installed copy, run `git pull` in the cloned folder, then:

```bash
# Windows (PowerShell)
Copy-Item -Recurse -Force plangenerate\* "$HOME\.claude\skills\plangenerate"

# Linux / macOS
cp -r plangenerate/. ~/.claude/skills/plangenerate/
```

Updating the skill does not change the plans already written in your projects.

Then open your project folder (it can be empty) and run:

| Command | Does |
|---|---|
| `/plangenerate <your idea>` | Plan a new project |
| `/plangenerate Audit this code and plan the rest` | Plan around existing code, with an audit |
| `/plangenerate` | On a planned project: show where you are and ask how to continue |

An audit of existing code happens only when you ask for it.

### Example run

```
You:     /plangenerate A Windows app that turns my recipe photos into a searchable cookbook

Claude:  (reads the folder, then asks)
         Who is it for?          Just me / Family / Public release
         First version needs?    Import and search / Editing too / Sharing too
         Online services OK?     Fully offline / Online allowed
         What does done mean?    ...

Claude:  (researches, writes the files)
         Verdict: go with changes - handwriting recognition is weak offline [unverified].
         6 phases. 2 open questions, with suggested defaults. Waiting for you.

You:     build phase 1
```

The example is an illustration; your questions and plan depend on your project.

### After planning

| Say | Claude does |
|---|---|
| `build phase 1` | Builds that phase, runs its checks, logs the result, stops |
| `build phases 2 to 4` | Same for each, stopping at the first failure |
| `build the next phase` | Picks the lowest unfinished phase that isn't blocked |

## What It Creates

```
your-project/
├── CLAUDE.md          # rules every session loads: build protocol, commands, git
└── Plan/
    ├── brief.md       # your request and answers, in your words
    ├── plan.md        # research, verdict, architecture, decisions, phases, risks
    ├── structure.md   # folder tree, designed before coding
    ├── progress.md    # phase checklist, current state, next step, session log
    └── research.md    # only when the research is long
```

All planning documents go in `Plan/`. `CLAUDE.md` sits in the project root because Claude Code reads it
there; if you already have one, the skill asks before adding to it.

`brief.md` holds your prompt and answers word for word, so the skill lists `Plan/` and `CLAUDE.md` in
`.gitignore`. To publish them, remove those lines and push them yourself, or ask Claude to.

## Project Structure

```
plangenerate_claude-skill/
├── plangenerate/                    # the skill (copy this folder)
│   ├── SKILL.md                     # instructions Claude follows
│   ├── references/                  # templates for the files it writes
│   │   ├── brief-template.md
│   │   ├── plan-template.md
│   │   ├── structure-template.md
│   │   ├── progress-template.md
│   │   ├── research-template.md
│   │   └── claude-md-template.md
│   └── scripts/
│       └── check_plan.py            # validates the finished plan
├── README.md
└── LICENSE
```

The skill is written for Claude Code. It uses the `disable-model-invocation` field, which uploads to
claude.ai do not accept.

## License

MIT — see [LICENSE](LICENSE).
