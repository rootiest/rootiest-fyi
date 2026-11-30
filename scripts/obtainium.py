#!/usr/bin/env python3
# Copyright (C) 2026 Chris Laprade (chris@rootiest.com)
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Assemble the apps page's Obtainium import file, and print each app's one-tap link.

Usage: python3 scripts/obtainium.py APP_JSON... [--out FILE]

  APP_JSON  an app repository's obtainium/*.json (an Obtainium export: {"apps": [...]}),
            for example ~/projects/rootiest-status-android/obtainium/rootiest-status.json
  --out     where to write every app in one export (default site/apps/rootiest-apps.json)

Run it when an app's Obtainium settings change, then paste the printed links into
content/pages/apps.html. Standard library only.
"""
import argparse
import json
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REDIRECT = "https://apps.obtainium.imranr.dev/redirect?r=obtainium://app/"


def one_tap(app):
    """The link that opens Obtainium's add-app screen with APP's settings filled in."""
    return REDIRECT + urllib.parse.quote(json.dumps(app, separators=(",", ":"), ensure_ascii=False), safe="")


def main():
    """Merge the given exports into one, write it, and print every app's id, name and one-tap link."""
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out", default=str(ROOT / "site" / "apps" / "rootiest-apps.json"))
    a = ap.parse_args()
    apps = []
    for f in a.files:
        data = json.loads(Path(f).read_text())
        if not isinstance(data, dict) or not isinstance(data.get("apps"), list):
            sys.exit(f"obtainium.py: {f}: not an Obtainium export ({{\"apps\": [...]}})")
        apps += data["apps"]
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"apps": apps}, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {len(apps)} apps to {out}")
    for app in apps:
        print(f"\n{app['id']} ({app['name']})\n{one_tap(app)}")


if __name__ == "__main__":
    main()
