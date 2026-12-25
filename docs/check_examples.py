"""Compare the documentation tables with the source. Standard library only.

It reads the source as text and as an AST. It does not import the package.
"""
import ast
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = (ROOT / "ovos_docs_viewer" / "ovos_docs.py").read_text(encoding="utf-8")
PROJECT = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]

errors = []


def page(name):
    return (ROOT / name).read_text(encoding="utf-8")


def check(label, documented, actual):
    print(f"compared {label}")
    if documented != actual:
        errors.append(f"{label}: documented {documented!r}, source {actual!r}")


def assigned(name):
    """Value of the first module-level literal assigned to a name."""
    for node in ast.parse(SOURCE).body:
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            target = node.targets[0] if isinstance(node, ast.Assign) else node.target
            if isinstance(target, ast.Name) and target.id == name:
                return ast.literal_eval(node.value)
    raise KeyError(name)


def rows(text, heading):
    """Cells of each body row of the table under a `## heading`."""
    section = text.split(f"## {heading}\n", 1)[1].split("\n## ", 1)[0]
    table = [line for line in section.splitlines() if line.startswith("|")]
    return [[cell.strip() for cell in line.strip("|").split("|")] for line in table[2:]]


urls = assigned("DOCS_URLS")
subdirs = assigned("DOCS_SUBDIR")
skills = assigned("SKILLS")
keys = ["skills", *urls]

sets_page = page("docs/documentation-sets.md")
table = {r[0].strip("`"): r for r in rows(sets_page, "Keys")}
check("keys in the sets table", sorted(table), sorted(keys))
for key, url in urls.items():
    subdir = subdirs.get(key, "docs")
    row = table.get(key, ["", "", "", ""])
    check(f"URL of {key}", row[2].strip("`"), url)
    check(f"folder of {key}", row[3].strip("`"), f"{key}/{subdir}" if subdir else key)
check("folder of skills", table.get("skills", ["", "", "", ""])[3].strip("`"), "skills/docs")

found = re.search(r"each of (\d+) skill repositories", sets_page)
check("number of skills", int(found.group(1)) if found else None, len(skills))
check("skill branch", 'SKILLS = [f"{s}/raw/refs/heads/dev/README.md" for s in SKILLS]' in SOURCE
      and "`dev` branch" in sets_page, True)

readme = page("README.md")
sentence = re.search(r"^The keys are (.+?)\. Press", readme, re.M)
check("keys in README.md", sorted(re.findall(r"`([^`]+)`", sentence.group(1))) if sentence else None,
      sorted(keys))
check("number of sets in docs/index.md",
      int(re.search(r"(\d+) documentation sets", page("docs/index.md")).group(1)), len(keys))

tree = page("docs/cache.md").split("```text\n", 1)[1].split("```", 1)[0]
shown = sorted(re.findall(r"^[├└]── (\S+)$", tree, re.M))
expected = ["skills/docs/<repository>.md"]
for key, url in urls.items():
    subdir = subdirs.get(key, "docs")
    if url.endswith(".zip"):
        expected.append(f"{key}/{subdir}/" if subdir else f"{key}/")
    else:
        expected.append(f"{key}/{subdir}/{key}.md")
check("cache tree", shown, sorted(expected))

viewer = page("docs/viewer.md")
quit_keys = [b[0] for b in ast.literal_eval(re.search(r"BINDINGS = (\[.*\])", SOURCE).group(1))]
check("quit key", [r[0].strip("`") for r in rows(viewer, "Keys") if r[1] == "Quit"], quit_keys)
width = re.search(r'styles\.width = "(\d+%)"', SOURCE).group(1)
check("tree width", re.search(r"uses (\d+%) of the width", viewer).group(1), width)
for message, _ in rows(viewer, "Messages"):
    # the fixed text before the first placeholder must be in a source string
    fixed = message.strip("`").split("<")[0].rstrip()
    check(f"message {fixed!r}", fixed in SOURCE, True)

script, target = next(iter(PROJECT["scripts"].items()))
check("script name", f"{script} technical" in readme, True)
check("script target", target, "ovos_docs_viewer.ovos_docs:launch")
check("install line", f"uv pip install --prerelease=allow {PROJECT['name']}\n" in readme, True)

for error in errors:
    print(f"DIFFERENT  {error}")
print(f"differences: {len(errors)}")
sys.exit(1 if errors else 0)
