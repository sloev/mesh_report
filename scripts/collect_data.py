#!/usr/bin/env python3
"""Refresh the package statistics in data/ from public, unauthenticated sources.

PyPI:   the public ClickHouse mirror of PyPI's download log
crates: the crates.io API

The 30-day window defaults to the one the report uses, so a re-run reproduces
its figures. Pass --start/--end (YYYY-MM-DD) to move it.
"""
from __future__ import annotations

import argparse
import csv
import datetime
import io
import json
import time
import urllib.request
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
CLICKHOUSE = "https://sql-clickhouse.clickhouse.com/?user=demo"
AGENT = {"User-Agent": "mesh-report-data-collector"}
PACKAGES = ("rns", "lxmf", "nomadnet", "meshtastic", "meshcore")
INSTALLERS = "('pip','uv','poetry','pdm','pipx')"
# Repository path fragment -> name used in the report.
CRATE_FAMILIES = {
    "freetakteam/lxmf-rs": "LXMF-rs (FreeTAKTeam)",
    "lelloman/": "rns-rs / lxmf-rs (lelloman)",
    "beechatnetworksystemsltd/": "Reticulum-rs (Beechat)",
    "kenakafrosty/": "Prns",
}


def query(sql: str) -> list[list[str]]:
    request = urllib.request.Request(CLICKHOUSE, (sql + " FORMAT CSVWithNames").encode(), AGENT)
    with urllib.request.urlopen(request, timeout=90) as response:
        return list(csv.reader(io.StringIO(response.read().decode())))


def write(name: str, rows: list[list]) -> None:
    with (DATA / name).open("w", newline="", encoding="utf-8") as handle:
        csv.writer(handle, lineterminator="\n").writerows(rows)
    print(f"data/{name}: {len(rows) - 1} rows")
    stamp(name)


def stamp(name: str) -> None:
    """Record when a file was fetched; the charts print this date."""
    path = DATA / "fetched.csv"
    with path.open(encoding="utf-8") as handle:
        dates = {row["file"]: row["fetched"] for row in csv.DictReader(handle)}
    dates[name] = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    with path.open("w", newline="", encoding="utf-8") as handle:
        csv.writer(handle, lineterminator="\n").writerows([["file", "fetched"], *sorted(dates.items())])


def crates() -> list[list]:
    found = {}
    for term in ("reticulum", "lxmf", "prns"):
        url = f"https://crates.io/api/v1/crates?q={term}&per_page=100"
        with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=60) as response:
            for crate in json.load(response)["crates"]:
                found[crate["name"]] = crate
        time.sleep(1)  # crates.io asks for at most one request per second
    rows = [["family", "crate", "version", "downloads_all_time", "downloads_90_days", "created", "updated"]]
    for crate in sorted(found.values(), key=lambda c: -c["downloads"]):
        repository = (crate["repository"] or "").lower()
        family = next((name for key, name in CRATE_FAMILIES.items() if key in repository), None)
        if family:
            rows.append([family, crate["name"], crate["max_version"], crate["downloads"],
                         crate["recent_downloads"], crate["created_at"][:10], crate["updated_at"][:10]])
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", default="2026-11-22")
    parser.add_argument("--end", default="2026-12-21")
    args = parser.parse_args()
    DATA.mkdir(exist_ok=True)
    window = f"date BETWEEN toDate('{args.start}') AND toDate('{args.end}')"
    columns = ", ".join(f"sumIf(count, project='{p}') AS {p}" for p in PACKAGES)

    write("pypi_monthly.csv", query(
        f"SELECT formatDateTime(month, '%Y-%m') AS period, {columns} FROM pypi.pypi_downloads_per_month "
        f"WHERE project IN {PACKAGES} AND month <= toDate('{args.end}') GROUP BY period ORDER BY period"))
    write("pypi_ci_monthly.csv", query(
        "SELECT formatDateTime(date, '%Y-%m') AS period, countIf(ci='true') AS in_ci, countIf(ci!='true') AS not_flagged_ci "
        f"FROM pypi.pypi WHERE project='rns' AND installer IN {INSTALLERS} "
        "AND date >= '2026-07-01' AND date < '2026-12-01' GROUP BY period ORDER BY period"))
    write("pypi_rns_source_30d.csv", query(
        f"SELECT multiIf(installer IN {INSTALLERS} AND ci='true', 'installer, CI', "
        f"installer IN {INSTALLERS}, 'installer, not flagged CI', installer='bandersnatch', 'mirror', "
        "installer='Browser', 'browser', 'unknown or other') AS source, count() AS downloads "
        f"FROM pypi.pypi WHERE project='rns' AND {window} GROUP BY source ORDER BY downloads DESC"))
    write("pypi_rns_versions_30d.csv", query(
        f"SELECT version, count() AS downloads FROM pypi.pypi WHERE project='rns' AND {window} "
        f"AND installer IN {INSTALLERS} GROUP BY version ORDER BY downloads DESC, version"))
    write("crates.csv", crates())


if __name__ == "__main__":
    main()
