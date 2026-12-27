#!/usr/bin/env python3
"""Regression checks for real delivered resources, not merely declared Skills."""
from pathlib import Path
import json
import re
import sys
import zipfile
import yaml

ROOT = Path(__file__).resolve().parents[1]
version = sys.argv[1]
cfg = yaml.safe_load((ROOT / "gpt-project.yaml").read_text(encoding="utf-8"))
dist = ROOT / "dist"
errors = []
script_names = ("project_integrity.py", "validate_project.py", "export-book.py", "build_book.py")
for name in script_names:
    expected = ROOT / "templates" / "bokprojekt" / "scripts" / name
    if not expected.is_file():
        errors.append(f"Missing book template tool: {expected}")

for target in ("plugin", "claude-skills", "claude-plugin", "opencode"):
    f = dist / f"larobokskaparen-{target}-{version}.zip"
    with zipfile.ZipFile(f) as z:
        names = set(z.namelist())
        skill_prefix = ".opencode/skills" if target == "opencode" else "skills"
        publication = f"{skill_prefix}/bokprojekt-publicering/"
        if publication + "assets/19-project-template-bundle.md" not in names:
            errors.append(f"{target}: canonical full project template asset missing")
        # The complete project template is delivered as one canonical Knowledge
        # bundle, not as an additional directory asset inside every Skill ZIP.
        template_root = ROOT / "templates" / "bokprojekt"
        bundle_path = publication + "assets/19-project-template-bundle.md"
        if bundle_path in names:
            bundle = z.read(bundle_path).decode("utf-8")
            sections = re.findall(
                r"^## `([^`]+)`\s*\n````[^\n]*\n(.*?)\n````",
                bundle, flags=re.MULTILINE | re.DOTALL,
            )
            bundled_files = {}
            for rel, content in sections:
                if rel in bundled_files:
                    errors.append(f"{target}: duplicate project template section {rel}")
                bundled_files[rel] = (content + "\n").encode("utf-8")
            for source in template_root.rglob("*"):
                if not source.is_file() or "__pycache__" in source.parts or source.suffix in {".pyc", ".pyo"}:
                    continue
                rel = source.relative_to(template_root).as_posix()
                if rel not in bundled_files:
                    errors.append(f"{target}: missing project template section {rel}")
                elif bundled_files[rel] != source.read_bytes():
                    errors.append(f"{target}: project template content differs: {rel}")
        for name in script_names:
            found = publication + "scripts/" + name
            if found not in names:
                errors.append(f"{target}: {found} missing")
            elif z.read(found) != (ROOT / "templates" / "bokprojekt" / "scripts" / name).read_bytes():
                errors.append(f"{target}: {name} does not match canonical book template")
        if target in ("plugin", "claude-skills", "claude-plugin"):
            extra = [n for n in names if n.startswith(publication + "scripts/lib/")]
            if extra:
                errors.append(f"{target}: unexpected GPT Builder helpers {extra}")
        if target == "opencode":
            checks = {
                "gpt_book_build.ts": ['"--output-dir"', 'cwd: projectRoot'],
                "gpt_book_export.ts": ['"--format"', '"--output-dir"'],
                "gpt_project_integrity.ts": ['"verify"', 'projectRoot'],
                "gpt_project_validation.ts": ['projectRoot'],
            }
            for name, markers in checks.items():
                path = ".opencode/tools/" + name
                if path not in names:
                    errors.append(f"Missing OpenCode adapter: {path}")
                    continue
                body = z.read(path).decode("utf-8")
                if '"--project-root"' in body:
                    errors.append(f"OpenCode adapter has unsupported global flag: {name}")
                for marker in markers:
                    if marker not in body:
                        errors.append(f"OpenCode adapter {name} missing {marker}")

print(json.dumps({"result": "fail" if errors else "pass", "package_checks": 4,
                  "manual_host_execution_verified": False, "errors": errors},
                 ensure_ascii=False, indent=2))
sys.exit(1 if errors else 0)
