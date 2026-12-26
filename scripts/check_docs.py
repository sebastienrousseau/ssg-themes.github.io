#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""The repository's documents keep to the standard and to each other.

- README.md has the sections of README-TEMPLATE.md (sebastienrousseau/
  standards), in that order, and no unfilled {{TOKEN}}.
- Every link from a document to a file in the repository finds that file.
- VERSION, CITATION.cff and the newest CHANGELOG.md section agree, and the
  release has notes.
- No em dash in the documents a release touches.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

NAME = "SSG Themes"
SECTIONS = ("Contents", "Install", "Requirements", "Quick Start", f"The {NAME} ecosystem", "Capabilities at a glance",
            "Ecosystem comparison", "Benchmarks", "Features", "Configuration", "Examples", f"When not to use {NAME}",
            "Development", "Security", "Documentation", "Stability guarantees", "License")
HEADING = re.compile(r"^## (.+?)\s*$", re.MULTILINE)
TOKEN = re.compile(r"\{\{[A-Z0-9_]+\}\}|@@\w+@@")
LINK = re.compile(r"\]\((?!https?:|mailto:|#|/)([^)#\s]+)")
FENCE = re.compile(r"^```.*?^```", re.MULTILINE | re.DOTALL)
DOCUMENTS = ("README.md", "CONTRIBUTING.md", "DEVELOPMENT.md", "GOVERNANCE.md", "SUPPORT.md", "SECURITY.md",
             "docs/ARCHITECTURE.md", "docs/BENCHMARKS.md", "docs/POLICIES.md", "docs/WEBSITE-RUNBOOK.md")


def readme_errors(text: str) -> list[str]:
    found = tuple(HEADING.findall(FENCE.sub("", text)))
    errors = [] if found == SECTIONS else [f"README.md: sections are {found}, the template has {SECTIONS}"]
    return errors + [f"README.md: unfilled {token}" for token in sorted(set(TOKEN.findall(text)))]


def document_errors(root: Path, name: str) -> list[str]:
    path = root / name
    if not path.is_file():
        return [f"{name} is missing"]
    text = FENCE.sub("", path.read_text(encoding="utf-8"))
    errors = [f"{name}: no file {link}" for link in LINK.findall(text) if not (path.parent / link).exists()]
    return errors + ([f"{name}: has an em dash"] if "\u2014" in text else [])


def version_errors(root: Path) -> list[str]:
    def first(pattern: str, name: str) -> str | None:
        found = re.search(pattern, (root / name).read_text(encoding="utf-8"), re.MULTILINE)
        return found.group(1) if found else None
    versions = {"VERSION": first(r"^(\S+)", "VERSION"), "CITATION.cff": first(r"^version: (\S+)", "CITATION.cff"),
                "CHANGELOG.md": first(r"^## \[(\d[^\]]*)\]", "CHANGELOG.md")}
    errors = [f"versions differ: {versions}"] if len(set(versions.values())) != 1 else []
    notes = f"releases/v{versions['VERSION']}.md"
    return errors if (root / notes).is_file() else [*errors, f"{notes} is missing"]


def check(root: Path) -> list[str]:
    errors = readme_errors((root / "README.md").read_text(encoding="utf-8")) + version_errors(root)
    return errors + [error for name in DOCUMENTS for error in document_errors(root, name)]


def main() -> int:
    errors = check(Path(__file__).resolve().parent.parent)
    for error in errors:
        print(f"  FAIL  {error}", file=sys.stderr)
    print(f"docs: {len(DOCUMENTS)} documents, {len(errors)} fault(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
