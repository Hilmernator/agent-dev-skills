"""Check the package without network access: manifests agree, every skill has its frontmatter and the borrowed ones their licence, local links resolve."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MINE = {"blueprint", "code-validation", "qa-only", "orchestrator-review", "review-bugs", "review-performance"}
BORROWED = {"tdd", "diagnosing-bugs", "prototype", "interview-me", "doubt-driven-development", "ponytail", "asd-ste100"}
SKILLS = MINE | BORROWED


def problems(root):
    found = []
    manifest = json.loads((root / "plugin.json").read_text())
    if not re.fullmatch(r"\d+\.\d+\.\d+", manifest.get("version", "")):
        found.append("plugin.json: version is not MAJOR.MINOR.PATCH")
    for host in (".claude-plugin", ".codex-plugin"):
        overlay = json.loads((root / host / "plugin.json").read_text())
        found += [f"{host}/plugin.json: {key} differs from plugin.json" for key in ("name", "version", "description", "author") if overlay.get(key) != manifest.get(key)]
    present = {path.parent.name for path in (root / "skills").glob("*/SKILL.md")}
    if present != SKILLS:
        found.append(f"skills/: expected {sorted(SKILLS)}, found {sorted(present)}")
    for name in present:
        head = (root / "skills" / name / "SKILL.md").read_text().split("---")[1]
        if not re.search(rf"^name: {re.escape(name)}$", head, re.M) or not re.search(r"^description: \S", head, re.M):
            found.append(f"skills/{name}/SKILL.md: frontmatter needs name: {name} and a description")
    for path in root.rglob("*.md"):
        if ".git" in path.parts or "node_modules" in path.parts:
            continue
        text = path.read_text()
        if "/Users/" in text:
            found.append(f"{path.relative_to(root)}: machine-specific path")
        for target in re.findall(r"\]\(([^)\s]+)\)", text):
            local = target.split("#")[0]
            if local and not re.match(r"[a-z][a-z0-9+.-]*:", local) and not (path.parent / local).exists():
                found.append(f"{path.relative_to(root)}: broken link {target}")
    found += [f"skills/{name}: no LICENSE from its author" for name in sorted(BORROWED) if not (root / "skills" / name / "LICENSE").is_file()]
    return found


if __name__ == "__main__":
    found = problems(ROOT)
    for problem in found:
        print("problem: " + problem)
    print(f"Package {'invalid' if found else 'valid'}: {len(SKILLS)} skills, manifests, licences and links checked.")
    sys.exit(1 if found else 0)
