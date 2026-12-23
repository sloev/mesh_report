#!/usr/bin/env python3
"""Build the report site: the README as a readable page, with its revision history."""
from __future__ import annotations

import difflib
import html
import json
import re
import shutil
import subprocess
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
ASSETS = ROOT / "assets"
DOCS = ROOT / "docs"
TEMPLATE = Path(__file__).with_name("site_template.html")
REPO_URL = "https://github.com/sloev/mesh_report"


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True)


def render_markdown(source: str) -> str:
    rendered = markdown.markdown(
        source,
        extensions=["extra", "toc", "sane_lists", "smarty"],
        output_format="html5",
    )
    # Wide tables scroll inside their own box on small screens.
    rendered = re.sub(r"<table>.*?</table>", r'<div class="scroll" tabindex="0">\g<0></div>', rendered, flags=re.S)
    return re.sub(r"<p>(<img [^>]*>)</p>", r"<figure>\1</figure>", rendered)


def plain_text(fragment: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", fragment)).strip()


def summary(rendered: str) -> tuple[str, str]:
    """The document's own title and italic standfirst, for the page metadata."""
    title = re.search(r"<h1[^>]*>(.*?)</h1>", rendered, re.S)
    standfirst = re.search(r"</h1>\s*<p><em>(.*?)</em></p>", rendered, re.S)
    return (plain_text(title[1]) if title else "Mesh Report",
            plain_text(standfirst[1]) if standfirst else "A report on the Reticulum ecosystem.")


def render_diff(previous: str | None, current: str) -> tuple[str, int, int]:
    if previous is None:
        return (
            '<p class="diff-empty">This is the first recorded version of the document.</p>',
            0,
            0,
        )

    lines = list(difflib.unified_diff(
        previous.splitlines(),
        current.splitlines(),
        fromfile="Previous revision",
        tofile="This revision",
        n=3,
        lineterm="",
    ))
    additions = sum(1 for line in lines if line.startswith("+") and not line.startswith("+++"))
    deletions = sum(1 for line in lines if line.startswith("-") and not line.startswith("---"))
    if not additions and not deletions:
        return '<p class="diff-empty">No textual changes in this revision.</p>', 0, 0

    rows = []
    for line in lines:
        if line.startswith(("---", "+++")):
            continue
        if line.startswith("@@"):
            rows.append(f'<div class="diff-hunk">{html.escape(line)}</div>')
        elif line.startswith("+"):
            rows.append(f'<div class="diff-add"><span aria-hidden="true">+</span>{html.escape(line[1:])}</div>')
        elif line.startswith("-"):
            rows.append(f'<div class="diff-del"><span aria-hidden="true">−</span>{html.escape(line[1:])}</div>')
        else:
            rows.append(f'<div class="diff-context"><span aria-hidden="true"> </span>{html.escape(line[1:] if line.startswith(" ") else line)}</div>')
    return '<div class="diff-lines">' + "".join(rows) + "</div>", additions, deletions


def readme_history() -> list[dict[str, str | int]]:
    # This path filter is deliberate: UI, CSS, workflow and build commits never
    # become document revisions. Only commits that change README.md are shown.
    raw = git(
        "log", "--follow", "--reverse",
        "--format=%H%x1f%cI%x1f%an%x1f%s",
        "--", "README.md",
    )
    entries: list[dict[str, str | int]] = []
    previous_source: str | None = None

    for line in raw.splitlines():
        if not line:
            continue
        sha, committed_at, author, subject = line.split("\x1f", 3)
        try:
            source = git("show", f"{sha}:README.md")
        except subprocess.CalledProcessError:
            continue
        diff_html, additions, deletions = render_diff(previous_source, source)
        entries.append({
            "sha": sha,
            "short_sha": sha[:7],
            "date": committed_at,
            "author": author,
            "subject": subject,
            "html": render_markdown(source),
            "diff_html": diff_html,
            "additions": additions,
            "deletions": deletions,
            "url": f"{REPO_URL}/commit/{sha}",
        })
        previous_source = source

    if not entries:
        source = README.read_text(encoding="utf-8")
        diff_html, additions, deletions = render_diff(None, source)
        entries.append({
            "sha": "working-tree",
            "short_sha": "working",
            "date": "",
            "author": "Working tree",
            "subject": "Current README",
            "html": render_markdown(source),
            "diff_html": diff_html,
            "additions": additions,
            "deletions": deletions,
            "url": f"{REPO_URL}/blob/main/README.md",
        })
    return entries


def main() -> None:
    if not README.exists():
        raise SystemExit("README.md was not found")
    DOCS.mkdir(exist_ok=True)
    history = readme_history()
    payload = json.dumps(history, ensure_ascii=False).replace("</", "<\\/")
    latest = str(history[-1]["html"])
    title, description = summary(latest)
    values = {
        "TITLE": html.escape(title),
        "DESCRIPTION": html.escape(description),
        "REPO_URL": REPO_URL,
        "ARTICLE": latest,
        "HISTORY": payload,
    }
    # One pass, so placeholder-like text inside the document is left alone.
    page = re.sub(r"__(TITLE|DESCRIPTION|REPO_URL|ARTICLE|HISTORY)__", lambda m: values[m[1]],
                  TEMPLATE.read_text(encoding="utf-8"))
    (DOCS / "index.html").write_text(page, encoding="utf-8")
    if ASSETS.is_dir():
        shutil.copytree(ASSETS, DOCS / "assets", dirs_exist_ok=True)
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Built docs/index.html with {len(history)} README revision(s).")


if __name__ == "__main__":
    main()
