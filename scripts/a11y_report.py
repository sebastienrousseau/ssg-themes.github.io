#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Fail unless every theme's generated accessibility report is clean.

`ssg build` writes public/<theme>/accessibility-report.json. This used to
be inline Python in build.yml, so `make check` never ran it and a failure
showed up only in CI.

The generator reports an image with alt="", the correct marking for a
decorative image, as missing alt text. A missing-alt report fails only when
the built page has an <img> with that src and no alt attribute
(facts.confirmed); every other issue fails as reported.
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from facts import confirmed

# Derived from themes/ rather than named literally. SaaS shipped
# and deployed while this list still read apex/research/velocity, so
# its report was generated and never once asserted on.
themes = sorted(p.name for p in pathlib.Path("themes").iterdir() if p.is_dir())
if not themes:
    sys.exit("no themes found under themes/")
print(f"asserting on: {', '.join(themes)}")
failed = False
for theme in themes:
    p = pathlib.Path("public") / theme / "accessibility-report.json"
    # A theme that produced no report is a hole, not a pass.
    if not p.exists():
        print(f"{theme}: MISSING {p}")
        failed = True
        continue
    data = json.loads(p.read_text())
    kept = confirmed(p)
    reported = data.get("total_issues", -1)
    print(f"{theme}: {len(kept)} issue(s) across {data.get('pages_scanned')} page(s)"
          + (f" ({reported - len(kept)} decorative alt=\"\" report(s) set aside)" if reported != len(kept) else ""))
    if kept or reported < 0:
        failed = True
        for path, issue in kept:
            print(f"  {path}: {issue}")
sys.exit(1 if failed else 0)
