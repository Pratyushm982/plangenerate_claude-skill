"""Check the planning files written by the plangenerate skill.

Usage: python check_plan.py [project_root]
Exit code 1 if there are errors. Reads files only.
"""
import re
import sys
from pathlib import Path

REQUIRED = ["brief.md", "plan.md", "structure.md", "progress.md"]
ALLOWED = set(REQUIRED) | {"research.md"}
PHASE_PARTS = ["Goal", "Tasks", "Deliverables", "Done when", "Risks"]
PLAN_SECTIONS = ["Overview", "Viability", "Architecture", "Tech stack",
                 "Project structure", "Setup", "Decisions", "Phases", "Open questions"]
PROGRESS_SECTIONS = ["Phase checklist", "Current state", "Session log"]
PLACEHOLDER = re.compile(r"\{\{[^}\n]*\}\}")

TEMPLATES = Path(__file__).resolve().parent.parent / "references"


def without_code(text):
    return re.sub(r"```.*?```", "", text, flags=re.S)


def template_placeholders():
    """Only the templates' own blanks count, so Jinja, Vue or Actions syntax passes."""
    found = set()
    for template in TEMPLATES.glob("*-template.md"):
        found.update(PLACEHOLDER.findall(template.read_text(encoding="utf-8-sig")))
    return found


def unfilled(text, known):
    text = re.sub(r"(?<!`)`[^`\n]+`(?!`)", "", text)  # inline code is quoted on purpose
    return sorted(set(PLACEHOLDER.findall(text)) & known)


def check(root):
    errors, warnings = [], []
    plan_dir = root / "Plan"
    texts = {}
    for name in REQUIRED:
        path = plan_dir / name
        if path.is_file():
            texts[name] = path.read_text(encoding="utf-8-sig", errors="replace")
        else:
            errors.append(f"missing Plan/{name}")
    if plan_dir.is_dir():
        for item in sorted(plan_dir.iterdir()):
            if item.name not in ALLOWED:
                warnings.append(f"unexpected item in Plan/: {item.name}")

    known = template_placeholders()
    if not known:
        warnings.append("templates not found: placeholders were not checked")
    for name, text in texts.items():
        # brief.md holds the user's own words, which may contain braces
        if name == "brief.md":
            continue
        for match in unfilled(text, known):
            errors.append(f"Plan/{name}: unfilled placeholder {match}")

    for name, sections in (("plan.md", PLAN_SECTIONS), ("progress.md", PROGRESS_SECTIONS)):
        if name in texts:
            headings = " | ".join(re.findall(r"^#{2,3} (.+)$", without_code(texts[name]), re.M)).lower()
            for section in sections:
                if section.lower() not in headings:
                    errors.append(f"Plan/{name}: no '{section}' section")
            lower = texts[name].lower()
            for rule, word in (("read-first", "before doing anything"), ("phase gate", "range")):
                if word not in lower:
                    errors.append(f"Plan/{name}: {rule} rule is missing")

    plan_phases = []
    if "plan.md" in texts:
        # blank out fenced blocks so '#' comments in commands don't end a phase
        blocks = re.split(r"^(?=#{2,3} )", without_code(texts["plan.md"]), flags=re.M)
        for block in blocks:
            head = re.match(r"### Phase (\d+):", block)
            if not head:
                continue
            number = int(head.group(1))
            plan_phases.append(number)
            for part in PHASE_PARTS:
                if f"**{part}" not in block:
                    errors.append(f"Plan/plan.md: Phase {number} has no '{part}'")
        if not plan_phases:
            errors.append("Plan/plan.md: no '### Phase N:' headings")
        if len(plan_phases) != len(set(plan_phases)):
            errors.append("Plan/plan.md: duplicate phase numbers")

    if "progress.md" in texts:
        listed = [int(n) for n in re.findall(
            r"^- \[[ xX]\] Phase (\d+):", without_code(texts["progress.md"]), re.M)]
        if plan_phases and sorted(listed) != sorted(plan_phases):
            errors.append(f"phases differ: plan.md has {plan_phases}, progress.md has {listed}")

    claude = root / "CLAUDE.md"
    if not claude.is_file():
        warnings.append("no CLAUDE.md: later sessions will not load the plan automatically")
    else:
        text = claude.read_text(encoding="utf-8-sig", errors="replace")
        if "Plan/" not in text:
            warnings.append("CLAUDE.md does not mention Plan/")
        for match in unfilled(text, known):
            warnings.append(f"CLAUDE.md: possibly unfilled placeholder {match}")

    ignore = root / ".gitignore"
    ignored = set()
    if ignore.is_file():
        ignored = {line.strip().strip("/") for line in
                   ignore.read_text(encoding="utf-8-sig", errors="replace").splitlines()}
    for name in ("Plan", "CLAUDE.md"):
        if name not in ignored:
            warnings.append(f".gitignore does not list {name}: it could reach GitHub")
    return errors, warnings


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    errors, warnings = check(root)
    for line in errors:
        print(f"ERROR: {line}")
    for line in warnings:
        print(f"WARNING: {line}")
    print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
