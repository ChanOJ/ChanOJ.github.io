#!/usr/bin/env python3
"""Render sites.json into index.html (site cards) and privacy.html (the sites' hostnames),
as static HTML, no JavaScript.

Usage: python3 scripts/build.py          rewrite index.html and privacy.html
       python3 scripts/build.py --check  exit 1 if either is out of date
"""
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!-- sites:start -->", "<!-- sites:end -->"
HOSTS_START, HOSTS_END = "<!-- hosts:start -->", "<!-- hosts:end -->"
DATE = re.compile(r"\d{4}(-\d{2}(-\d{2})?)?")
CONTRIBUTION = {"cod": "code", "gfx": "graphics", "hst": "hosting"}
# Card texts stay capped at 200 characters: longer ones fail the build.
MAX_DESCRIPTION, MAX_CHANGES = 200, 200
LINK = 'target="_blank" rel="noopener noreferrer"'


def original_line(s, original):
    e = html.escape
    addr = e(re.sub(r"^https?://", "", s["original_url"]).rstrip("/"))
    if s.get("archive_url"):
        addr = f'<a href="{e(s["archive_url"])}" {LINK}>{addr}</a>'
    return f'        <p class="original">Original address: {addr}</p>'


def card(s):
    e = html.escape
    for field, limit in (("description", MAX_DESCRIPTION), ("changes", MAX_CHANGES)):
        if len(s[field]) > limit:
            sys.exit(f'{s["title"]}: "{field}" is {len(s[field])} characters, the limit is {limit}')
    for t in s.get("contribution", []):
        if t not in CONTRIBUTION:
            sys.exit(f'{s["title"]}: unknown contribution "{t}"')
    original = s.get("original_url")
    out = [
        "    <li>",
        '      <div class="text">',
        f'        <h2><a href="{e(s["url"])}" {LINK}>{e(s["title"])}</a></h2>',
        f'        <p>{e(s["description"])}</p>',
        f'        <p class="changes">{e(s["changes"])}</p>',
        f'        <p class="contribution">My contribution: {e(", ".join(CONTRIBUTION[t] for t in s["contribution"]))}</p>',
        *([original_line(s, original)] if original else []),
        f'        <p class="meta"><a href="{e(s["repo"])}" {LINK}>Source on GitHub</a></p>',
        "      </div>",
    ]
    if s.get("image"):
        out += [
            f'      <a href="{e(s["url"])}" tabindex="-1" {LINK}>',
            f'        <img class="shot" src="{e(s["image"])}" alt="Screenshot of {e(s["title"])}" width="800" height="600" loading="lazy">',
            "      </a>",
        ]
    out.append("    </li>")
    return "\n".join(out)


def fill(name, start, end, body):
    """Return (current, rendered) text of ROOT/name with body between start and end."""
    page = (ROOT / name).read_text(encoding="utf-8")
    new, n = re.subn(
        re.escape(start) + r".*?" + re.escape(end),
        lambda _: f"{start}\n{body}\n    {end}",
        page,
        flags=re.S,
    )
    if n != 1:
        sys.exit(f"{name} must contain exactly one {start} ... {end} block")
    return page, new


def render():
    sites = json.loads((ROOT / "sites.json").read_text(encoding="utf-8"))
    for s in sites:
        if not DATE.fullmatch(s.get("date", "")):
            sys.exit(f'{s.get("title")}: "date" must be YYYY, YYYY-MM or YYYY-MM-DD')
    # "date" strings sort chronologically; a less precise date comes before a more precise one
    # of the same period (1999 before 1999-09).
    sites.sort(key=lambda s: (s["date"], s["title"].casefold()))
    # The privacy page covers every host the cards link to (bunny.net pull zones).
    hosts = sorted({urlsplit(s["url"]).hostname for s in sites})
    return {
        "index.html": fill("index.html", START, END, "\n".join(card(s) for s in sites)),
        "privacy.html": fill(
            "privacy.html", HOSTS_START, HOSTS_END,
            "\n".join(f"    <li>{html.escape(h)}</li>" for h in hosts),
        ),
    }


pages = render()
if "--check" in sys.argv:
    stale = [name for name, (page, new) in pages.items() if page != new]
    if stale:
        sys.exit(f"{', '.join(stale)} out of date: run python3 scripts/build.py")
    print("index.html and privacy.html are up to date")
else:
    for name, (page, new) in pages.items():
        (ROOT / name).write_text(new, encoding="utf-8")
    print("index.html and privacy.html updated")
