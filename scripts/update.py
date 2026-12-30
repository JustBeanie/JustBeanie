"""Refreshes the open source numbers on the profile page.

    python scripts/update.py

Reads the public list kept in JustBeanie/oss-contributions, redraws the two ledger pictures
and rewrites the marked parts of README.md. Needs nothing outside the standard library.
"""

import json
import re
import urllib.request
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = "https://raw.githubusercontent.com/JustBeanie/oss-contributions/master/data/"
FONT = "'Segoe UI',system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif"


def fetch(name):
    with urllib.request.urlopen(SOURCE + name, timeout=30) as reply:
        return json.load(reply)


def ledger(numbers):
    """Four numbers on a night hillside, joined by one signal line."""
    tiles = []
    for i, (value, label) in enumerate(numbers):
        x = 225 + i * 450
        tiles.append(
            f'<text class="n" x="{x}" y="150" style="animation-delay:{0.25 + i * 0.35:.2f}s">{value:,}</text>'
            f'<text class="l" x="{x}" y="202">{escape(label)}</text>'
            f'<g class="d" style="animation-delay:{0.25 + i * 0.35:.2f}s"><circle cx="{x}" cy="262" r="26" fill="#5EF29A" opacity=".16"/>'
            f'<circle cx="{x}" cy="262" r="10" fill="#001423" stroke="#5EF29A" stroke-width="6"/></g>'
        )
    title = ", ".join(f"{value:,} {label}" for value, label in numbers)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1800 340" width="1800" height="340" role="img" aria-label="{escape(title)}">
<style>
.n{{font:800 112px {FONT};fill:#5EF29A;text-anchor:middle;animation:up .8s ease-out backwards}}
.l{{font:600 31px {FONT};fill:#F7E8CC;text-anchor:middle}}
.t{{fill:none;stroke:#5EF29A;stroke-width:6;stroke-linecap:round;stroke-dasharray:1900;animation:draw 2s ease-out backwards}}
.d{{animation:up .6s ease-out backwards}}
.c{{fill:none;stroke:#1F8A78;stroke-width:3;opacity:.55}}
@keyframes draw{{from{{stroke-dashoffset:1900}}to{{stroke-dashoffset:0}}}}
@keyframes up{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<clipPath id="r"><rect width="1800" height="340" rx="28"/></clipPath>
<g clip-path="url(#r)"><rect width="1800" height="340" fill="#011C2E"/>
<path d="M0 250C180 190 300 215 470 235S760 175 960 215s330 40 480-5 260-20 360 0v130H0Z" fill="#0E202C"/>
<path class="c" d="M0 300c200-40 340 10 560-6s330-44 560-14 420 34 680-10M0 322c220-34 350 10 570-4s340-40 560-12 410 28 670-8"/>
<path class="t" d="M-10 268C90 250 150 262 225 262S480 248 675 262s280 16 450 0 260-14 450 0 160 2 240-10"/>
{"".join(tiles)}</g></svg>
"""


def ledger_small(numbers):
    """The same numbers in two rows, large enough to read on a phone."""
    tiles = "".join(
        f'<text class="n" x="{200 + i % 2 * 400}" y="{130 + i // 2 * 210}">{value:,}</text>'
        f'<text class="l" x="{200 + i % 2 * 400}" y="{178 + i // 2 * 210}">{escape(label)}</text>'
        for i, (value, label) in enumerate(numbers)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 460" width="800" height="460">
<style>.n{{font:800 100px {FONT};fill:#5EF29A;text-anchor:middle}}.l{{font:600 32px {FONT};fill:#F7E8CC;text-anchor:middle}}</style>
<rect width="800" height="460" rx="28" fill="#011C2E"/>
<path d="M0 222c110-20 200 6 330-2s290-18 470 4" fill="none" stroke="#1F8A78" stroke-width="4"/>
{tiles}</svg>
"""


def fill(text, name, body):
    pattern = re.compile(rf"(<!-- {name} -->\n).*?(<!-- /{name} -->)", re.S)
    text, count = pattern.subn(lambda found: found[1] + body + "\n" + found[2], text)
    if count != 1:
        raise SystemExit(f"README.md needs exactly one {name} block, found {count}")
    return text


def main():
    data, chosen = fetch("contributions.json"), fetch("highlights.json")
    merged = data["merged"]
    projects = {change["repository"] for change in merged}
    numbers = [
        (len(merged), "changes merged"),
        (len(projects), "outside projects"),
        (data["authored"], "pull requests in all"),
        (sum(data["downloads"].values()), "marketplace downloads"),
    ]
    (ROOT / "assets" / "ledger.svg").write_text(ledger(numbers), encoding="utf-8", newline="\n")

    (ROOT / "assets" / "ledger-small.svg").write_text(ledger_small(numbers), encoding="utf-8", newline="\n")

    lines = [
        f"- **[{item['title']}](https://github.com/{item['repository']}/pull/{item['number']})** in {item['repository']}. {item['text']}"
        for item in chosen["featured"][:3]
    ]
    readme = ROOT / "README.md"
    text = fill(readme.read_text(encoding="utf-8"), "highlights", "\n".join(lines))
    alt = ", ".join(f"{value:,} {label}" for value, label in numbers)
    picture = (
        '<a href="https://justbeanie.github.io/oss-contributions/"><picture>'
        '<source media="(max-width: 600px)" srcset="assets/ledger-small.svg">'
        f'<img src="assets/ledger.svg" width="100%" alt="{escape(alt)}"></picture></a>'
    )
    text = fill(text, "ledger", picture)
    readme.write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
