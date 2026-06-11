#!/usr/bin/env python3
"""Import the 38 example ISO/IEC 42001:2023 controls into a SimpleRisk instance through its API v2.

Needs SimpleRisk's API Extra, which provides API keys. Checked against the
SimpleRisk source for releases 20260917-001 and 20261105-001.

What it does:
  1. Finds the framework by name (GET /api/v2/governance/frameworks), or creates
     it (POST /api/v2/governance/frameworks).
  2. Reads each control page in controls/ and takes the Control Short Name,
     Long Name, Number, Description, Supplemental Guidance and Mitigation Percent.
  3. Skips any control whose number and short name already exist in SimpleRisk
     (number alone is not enough: ISO/IEC 27001 also uses numbers such as A.7.2
     and A.8.4 for different controls), then creates
     the rest (POST /api/v2/governance/controls), mapped to the framework with
     the control number as the reference.

Class, phase, family, priority and owner are left blank, because their ids
differ on every instance. Set them in SimpleRisk afterwards if you want them.

Usage:
  export SIMPLERISK_API_KEY=...            # from your SimpleRisk user profile
  python3 scripts/import_controls.py --url https://simplerisk.example.org --dry-run
  python3 scripts/import_controls.py --url https://simplerisk.example.org

Only the Python standard library is used.
"""
import argparse
import json
import os
import re
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

FIELDS = {
    "Control Short Name": "short_name",
    "Control Long Name": "long_name",
    "Control Number": "control_number",
    "Control Description": "description",
    "Supplemental Guidance": "supplemental_guidance",
    "Mitigation Percent": "mitigation_percent",
}


def parse_control(path):
    """Read the 'The control' table from one control page."""
    text = path.read_text(encoding="utf-8")
    section = text.split("## The control", 1)[-1].split("\n## ", 1)[0]
    control = {}
    for line in section.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 2 and cells[0] in FIELDS:
            control[FIELDS[cells[0]]] = cells[1]
    missing = {"short_name", "control_number"} - control.keys()
    if missing:
        raise ValueError(f"{path.name}: missing {', '.join(sorted(missing))}")
    pct = re.match(r"\d+", control.get("mitigation_percent", ""))
    control["mitigation_percent"] = pct.group(0) if pct else "0"
    return control


class SimpleRisk:
    def __init__(self, base_url, key, verify=True):
        self.base = base_url.rstrip("/") + "/api/v2"
        self.key = key
        self.ctx = None if verify else ssl._create_unverified_context()

    def call(self, method, path, form=None):
        data = urllib.parse.urlencode(form, doseq=True).encode() if form else None
        req = urllib.request.Request(self.base + path, data=data, method=method)
        req.add_header("X-API-KEY", self.key)
        req.add_header("Accept", "application/json")
        if data:
            req.add_header("Content-Type", "application/x-www-form-urlencoded")
        try:
            with urllib.request.urlopen(req, context=self.ctx, timeout=60) as resp:
                body = resp.read().decode() or "{}"
        except urllib.error.HTTPError as err:
            body = err.read().decode(errors="replace")
            raise RuntimeError(f"{method} {path} failed with HTTP {err.code}: {body[:300]}") from None
        return json.loads(body)

    def frameworks(self):
        return (self.call("GET", "/governance/frameworks").get("data") or {}).get("frameworks") or []

    def controls(self):
        return (self.call("GET", "/governance/controls").get("data") or {}).get("controls") or []

    def create_framework(self, name, description):
        out = self.call("POST", "/governance/frameworks", {"name": name, "description": description})
        return int(out["data"]["id"])

    def create_control(self, control, framework_id):
        form = dict(control)
        form["map_framework_id[]"] = [str(framework_id)]
        form["reference_name[]"] = [control["control_number"]]
        out = self.call("POST", "/governance/controls", form)
        return int(out["data"]["id"])


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--url", required=True, help="SimpleRisk base URL, for example https://simplerisk.example.org")
    ap.add_argument("--framework", default="ISO/IEC 42001:2023", help="framework name to map the controls to")
    ap.add_argument("--controls-dir", default=str(Path(__file__).resolve().parent.parent / "controls"))
    ap.add_argument("--dry-run", action="store_true", help="read the pages and show what would be sent, without calling the API")
    ap.add_argument("--insecure", action="store_true", help="skip TLS certificate checks (test servers only)")
    args = ap.parse_args()

    pages = sorted(Path(args.controls_dir).glob("A.*.md"),
                   key=lambda p: [int(n) for n in re.findall(r"\d+", p.name.split("-")[0])])
    controls = [parse_control(p) for p in pages]
    print(f"Read {len(controls)} controls from {args.controls_dir}")

    if args.dry_run:
        for c in controls:
            print(f"  would create {c['control_number']:8} {c['short_name']} ({c['mitigation_percent']}%)")
        return 0

    key = os.environ.get("SIMPLERISK_API_KEY")
    if not key:
        sys.exit("Set SIMPLERISK_API_KEY to an API key from your SimpleRisk profile (needs the API Extra).")
    sr = SimpleRisk(args.url, key, verify=not args.insecure)

    match = [f for f in sr.frameworks() if str(f.get("name", "")).strip().lower() == args.framework.lower()]
    if match:
        framework_id = int(match[0]["value"] if "value" in match[0] else match[0]["id"])
        print(f"Using framework '{args.framework}' (id {framework_id})")
    else:
        framework_id = sr.create_framework(args.framework, "Information technology, artificial intelligence: management system. Imported from iso42001-simplerisk-examples.")
        print(f"Created framework '{args.framework}' (id {framework_id})")

    existing = {(str(c.get("control_number", "")).strip(), str(c.get("short_name", "")).strip().lower()) for c in sr.controls()}
    created = skipped = 0
    for c in controls:
        if (c["control_number"], c["short_name"].strip().lower()) in existing:
            skipped += 1
            print(f"  skip   {c['control_number']:8} already in SimpleRisk")
            continue
        new_id = sr.create_control(c, framework_id)
        created += 1
        print(f"  create {c['control_number']:8} {c['short_name']} (id {new_id})")
    print(f"Done: {created} created, {skipped} skipped.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
