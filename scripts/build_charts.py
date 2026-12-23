#!/usr/bin/env python3
"""Draw the report's charts as standalone SVGs from the CSV files in data/.

The same files are used on GitHub and on the site.
"""
from __future__ import annotations

import csv
import datetime
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
ASSETS = ROOT / "assets"
WIDTH = 720

STYLE = """
.bg{fill:#fdfdfb}.ink{fill:#3a3a38}.dim{fill:#6b6b67}.grid{stroke:#e4e4df;stroke-width:1}
.a{fill:#555552}.b{fill:#a3a39d}.mark{stroke:#6b6b67;stroke-width:1.5;stroke-dasharray:6 4}
text{font-family:"Source Serif 4",Georgia,"Times New Roman",serif;font-size:14px}
.title{font-size:17px;font-weight:600}.num{font-variant-numeric:tabular-nums}
@media (max-width:520px){text{font-size:18px}.title{font-size:23px}}
"""


def rows(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def text(x: float, y: float, value: str, cls: str = "dim", anchor: str = "start") -> str:
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}">{escape(value)}</text>'


def column(x: float, top: float, width: float, base: float, cls: str, radius: float = 4) -> str:
    """A column with rounded top corners and a square foot."""
    r = min(radius, width / 2, max(0.0, base - top))
    return (f'<path class="{cls}" d="M{x:.1f} {base:.1f}V{top + r:.1f}q0 {-r:.1f} {r:.1f} {-r:.1f}'
            f'h{width - 2 * r:.1f}q{r:.1f} 0 {r:.1f} {r:.1f}V{base:.1f}z"/>')


def fetched(name: str) -> str:
    date = next(r["fetched"] for r in rows("fetched.csv") if r["file"] == name)
    day = datetime.date.fromisoformat(date)
    return f"{day.day} {day:%B %Y}"


def save(name: str, height: int, title: str, subtitle: str, source: str, data_file: str,
         description: str, body: list[str]) -> None:
    ASSETS.mkdir(exist_ok=True)
    body = [*body, text(20, height + 8, f"{source}, fetched {fetched(data_file)}")]
    height += 26
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" role="img" '
           f'aria-labelledby="t d"><title id="t">{escape(title)}</title><desc id="d">{escape(description)}</desc>'
           f'<style>{STYLE}</style><rect class="bg" width="{WIDTH}" height="{height}"/>'
           + text(20, 32, title, "ink title") + text(20, 53, subtitle) + "".join(body) + "</svg>\n")
    (ASSETS / name).write_text(svg, encoding="utf-8")
    print(f"assets/{name}")


def grid(ticks: list[int], ceiling: int, top: float, base: float, label) -> list[str]:
    out = []
    for tick in ticks:
        y = base - (base - top) * tick / ceiling
        out += [f'<line class="grid" x1="62" x2="700" y1="{y:.1f}" y2="{y:.1f}"/>',
                text(54, y + 4, label(tick), "dim num", "end")]
    return out


def thousands(value: int) -> str:
    return f"{value // 1000}K" if value else "0"


def downloads() -> None:
    data = [(r["period"], int(r["rns"])) for r in rows("pypi_monthly.csv") if r["period"] <= "2026-11"]
    top, base, ceiling = 84, 300, 80000
    body = grid([0, 20000, 40000, 60000, 80000], ceiling, top, base, thousands)
    step = 638 / len(data)
    for i, (month, value) in enumerate(data):
        x = 62 + i * step
        body.append(column(x + 1, base - (base - top) * value / ceiling, step - 2, base, "a", 2))
        if month.endswith("-01"):
            body.append(text(x, 320, month[:4]))
    body.append(text(694, base - (base - top) * data[-1][1] / ceiling - 8, "71,154", "ink num", "end"))
    save("rns-downloads.svg", 336, "Four times the downloads in one year",
         "Monthly PyPI downloads of rns, April 2020 to November 2026",
         "PyPI download log", "pypi_monthly.csv",
         "Monthly downloads stay under 10,000 until late 2024 and reach 71,154 in November 2026.", body)


def automation() -> None:
    data = rows("pypi_ci_monthly.csv")
    top, base, ceiling = 112, 300, 60000
    body = ['<rect class="a" x="20" y="70" width="11" height="11" rx="2"/>', text(37, 80, "Not flagged as CI"),
            '<rect class="b" x="205" y="70" width="11" height="11" rx="2"/>', text(222, 80, "Flagged as CI (automated builds)")]
    body += grid([0, 20000, 40000, 60000], ceiling, top, base, thousands)
    names = {"07": "July", "08": "August", "09": "September", "10": "October", "11": "November"}
    group = 638 / len(data)
    for i, row in enumerate(data):
        centre = 62 + group * (i + 0.5)
        for offset, key, cls in ((-25, "not_flagged_ci", "a"), (1, "in_ci", "b")):
            value = int(row[key])
            y = base - (base - top) * value / ceiling
            body.append(column(centre + offset, y, 24, base, cls))
            if i in (0, len(data) - 1):
                body.append(text(centre + (-2 if offset < 0 else 2), y - 7, f"{value / 1000:.1f}K", "ink num",
                                 "end" if offset < 0 else "start"))
        body.append(text(centre, 320, names[row["period"][-2:]], "dim", "middle"))
    save("rns-automation.svg", 336, "The late-2026 growth came from build machines",
         "rns downloads by pip, uv and similar installers, July to November 2026",
         "PyPI download log", "pypi_ci_monthly.csv",
         "CI downloads rose from 16,603 to 34,109 while other installs fell from 34,200 to 25,975.", body)


def commits() -> None:
    counts = {r["month"]: int(r["commits"]) for r in rows("qvist_commits_monthly.csv")}
    months = [f"{y}-{m:02d}" for y in (2024, 2025, 2026) for m in range(1, 13)][:35]
    top, base, ceiling = 84, 300, 400
    body = grid([0, 100, 200, 300, 400], ceiling, top, base, str)
    step = 638 / len(months)
    for i, month in enumerate(months):
        value = counts.get(month, 0)
        x = 62 + i * step
        if value:
            body.append(column(x + 1, base - (base - top) * value / ceiling, step - 2, base, "a"))
        if month.endswith("-01"):
            body.append(text(x, 320, month[:4]))
        if value == max(counts.values()):
            body.append(text(x + step / 2, base - (base - top) * value / ceiling - 7, str(value), "ink num", "middle"))
    x = 62 + 24 * step
    body += [f'<line class="mark" x1="{x:.1f}" x2="{x:.1f}" y1="{top}" y2="{base}"/>',
             text(x - 8, top + 12, "“Carrier Switch”", "ink", "end"), text(x - 8, top + 30, "28 December 2025", "dim", "end")]
    save("qvist-commits.svg", 336, "He stepped back from the public, not from the code",
         "Mark Qvist’s commits to Reticulum per month, 2024 to November 2026",
         "Git history", "qvist_commits_monthly.csv",
         "Commits per month are mostly under 100 before the December 2025 announcement and peak at 357 in May 2026.", body)


def concentration() -> None:
    data = sorted(rows("repo_activity.csv"), key=lambda r: -float(r["lead_author_share_pct"]))
    body, y = [], 74
    for row in data:
        share = float(row["lead_author_share_pct"])
        width = 440 * share / 100
        body += [text(168, y + 14, row["project"].removesuffix(" firmware"), "ink", "end"),
                 f'<path class="a" d="M180 {y}h{width - 4:.1f}q4 0 4 4v12q0 4 -4 4h{-(width - 4):.1f}z"/>',
                 text(180 + width + 9, y + 15, f"{share:.0f}%", "ink num")]
        y += 30
    save("maintainer-concentration.svg", y + 14, "The forks have the same problem as the original",
         "Share of non-merge commits by the busiest author, past 12 months",
         "Git histories", "repo_activity.csv",
         "; ".join(f'{r["project"]} {float(r["lead_author_share_pct"]):.0f}%' for r in data), body)


if __name__ == "__main__":
    downloads()
    automation()
    commits()
    concentration()
