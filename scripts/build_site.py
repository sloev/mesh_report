#!/usr/bin/env python3
"""Build a quiet, read-only README viewer with document-only revision history."""
from __future__ import annotations

import difflib
import html
import json
import subprocess
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
DOCS = ROOT / "docs"
REPO_URL = "https://github.com/sloev/mesh_report"


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True)


def render_markdown(source: str) -> str:
    return markdown.markdown(
        source,
        extensions=["extra", "toc", "sane_lists", "smarty"],
        output_format="html5",
    )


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
    page = PAGE.replace("__HISTORY__", payload).replace("__REPO_URL__", REPO_URL)
    (DOCS / "index.html").write_text(page, encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Built docs/index.html with {len(history)} README revision(s).")


PAGE = r"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#F7F5EF">
  <meta name="description" content="A read-only document with a navigable history of its revisions.">
  <title>Document history · Mesh Report</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;450;500;600&family=Source+Serif+4:opsz,wght@8..60,400;8..60,500;8..60,600;8..60,700&display=swap" rel="stylesheet">
  <style>
    :root {
      color-scheme: light;
      --paper: #F7F5EF;
      --ink: #292A25;
      --muted: #77766F;
      --line: #E2E0D8;
      --control: #3D4039;
      --added: #e8f1e5;
      --added-ink: #315b36;
      --removed: #f5e8e4;
      --removed-ink: #8a4037;
      --measure: 70ch;
      --serif: "Source Serif 4", Georgia, "Times New Roman", serif;
      --sans: "IBM Plex Sans", system-ui, sans-serif;
    }
    * { box-sizing: border-box; }
    html { scroll-behavior: smooth; }
    body {
      margin: 0;
      background: var(--paper);
      color: var(--ink);
      font: 18px/1.76 var(--serif);
      -webkit-font-smoothing: antialiased;
      text-rendering: optimizeLegibility;
    }
    a { color: inherit; text-decoration-color: #aaa79d; text-underline-offset: 3px; }
    a:hover { text-decoration-color: currentColor; }
    main { width: min(100%, calc(var(--measure) + 56px)); margin: 0 auto; padding: 48px 28px 112px; }
    article { overflow-wrap: anywhere; }
    article > h1:first-child {
      margin: 0 0 1.15rem;
      max-width: 24ch;
      font: 600 clamp(2rem, 5vw, 2.55rem)/1.16 var(--serif);
      letter-spacing: -.025em;
    }
    article h2 {
      margin: 2.65em 0 .65em;
      font: 600 1.55rem/1.25 var(--serif);
      letter-spacing: -.012em;
    }
    article h3 {
      margin: 2em 0 .55em;
      font: 600 1.22rem/1.35 var(--serif);
    }
    article p { margin: 1.12em 0; }
    article li { margin: .45em 0; padding-left: .2em; }
    article ul, article ol { padding-left: 1.35em; }
    article strong { font-weight: 700; }
    article em { color: #55564f; }
    article blockquote { margin: 1.8em 0; padding: .2em 1.2em; border-left: 2px solid #b9b5a9; color: var(--muted); }
    article blockquote p { color: inherit; }
    article code { font: .84em ui-monospace, SFMono-Regular, Consolas, monospace; background: #eeece5; padding: .12em .3em; border-radius: 3px; }
    article pre { overflow: auto; padding: 16px; background: #eeece5; border: 1px solid var(--line); }
    article pre code { padding: 0; background: none; }
    article hr { border: 0; border-top: 1px solid var(--line); margin: 2.8em 0; }
    .revision-info {
      display: flex; align-items: center; flex-wrap: wrap; gap: 7px 14px;
      margin: 0 0 22px; color: var(--muted); font: 13px/1.45 var(--sans);
    }
    .revision-info strong { color: var(--control); font-weight: 500; }
    .diff-toggle {
      margin-left: auto; padding: 3px 0; border: 0; border-bottom: 1px solid var(--line);
      background: transparent; color: var(--control); cursor: pointer; font: 500 12px var(--sans);
    }
    .diff-panel { margin: 0 0 30px; border: 1px solid var(--line); background: rgba(255,255,255,.32); }
    .diff-heading { display: flex; justify-content: space-between; gap: 12px; padding: 10px 13px; border-bottom: 1px solid var(--line); color: var(--muted); font: 500 12px var(--sans); }
    .diff-counts { white-space: nowrap; }
    .diff-counts .plus { color: var(--added-ink); }
    .diff-counts .minus { color: var(--removed-ink); }
    .diff-lines { overflow-x: auto; padding: 7px 0; font: 12px/1.65 ui-monospace, SFMono-Regular, Consolas, monospace; }
    .diff-lines > div { display: flex; min-width: max-content; padding: 0 12px; white-space: pre; }
    .diff-lines span { display: inline-block; width: 18px; flex: 0 0 18px; color: #8b8981; }
    .diff-add { background: var(--added); color: var(--added-ink); }
    .diff-del { background: var(--removed); color: var(--removed-ink); }
    .diff-hunk { margin: 5px 0; color: #77766f; background: #efede6; }
    .diff-empty { margin: 0; padding: 12px 13px; color: var(--muted); font: 13px/1.5 var(--sans); }
    .revision-bar {
      position: fixed; z-index: 10; inset: auto 0 0;
      min-height: 54px; border-top: 1px solid var(--line);
      background: rgba(247,245,239,.97); backdrop-filter: blur(10px);
      font: 12px/1.2 var(--sans); color: var(--control);
    }
    .revision-inner {
      width: min(100%, 980px); min-height: 54px; margin: auto; padding: 7px 18px;
      display: grid; grid-template-columns: auto minmax(90px,1fr) auto; align-items: center; gap: 17px;
    }
    .stepper { display: flex; align-items: center; gap: 8px; white-space: nowrap; }
    .step {
      width: 27px; height: 29px; padding: 0; border: 1px solid transparent;
      background: transparent; color: var(--control); cursor: pointer; font: 18px/1 var(--sans);
    }
    .step:hover:not(:disabled) { border-color: var(--line); }
    .step:disabled { opacity: .3; cursor: default; }
    .position { min-width: 36px; text-align: center; font-variant-numeric: tabular-nums; }
    input[type=range] { width: 100%; height: 2px; margin: 0; accent-color: #45483f; cursor: pointer; }
    .bar-meta { display: flex; align-items: center; gap: 12px; white-space: nowrap; color: var(--muted); }
    .bar-meta a { color: var(--control); text-decoration: none; border-bottom: 1px solid var(--line); }
    [hidden] { display: none !important; }
    :focus-visible { outline: 2px solid #77766f; outline-offset: 3px; }
    @media (max-width: 600px) {
      body { font-size: 17px; }
      main { padding: 35px 21px 100px; }
      article > h1:first-child { font-size: clamp(1.85rem, 8vw, 2.25rem); }
      .revision-inner { grid-template-columns: auto minmax(55px,1fr) auto; gap: 8px; padding: 6px 10px; }
      .bar-meta { gap: 7px; font-size: 11px; }
      .bar-meta .commit-label { display: none; }
      .revision-info { gap: 6px 10px; }
      .diff-toggle { margin-left: 0; }
    }
    @media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } }
  </style>
</head>
<body>
  <main>
    <article id="document"></article>
    <div class="revision-info" id="revision-info" aria-live="polite">
      <span id="revision-date"></span>
      <span>·</span>
      <strong id="revision-subject"></strong>
      <button class="diff-toggle" id="diff-toggle" type="button" aria-pressed="true">Hide changes</button>
    </div>
    <section class="diff-panel" id="diff-panel" aria-label="Changes in this revision">
      <div class="diff-heading">
        <span>Changes in this revision</span>
        <span class="diff-counts" id="diff-counts"></span>
      </div>
      <div id="diff-content"></div>
    </section>
  </main>

  <footer class="revision-bar" aria-label="Document revision navigation">
    <div class="revision-inner">
      <div class="stepper">
        <button class="step" id="previous" type="button" aria-label="Previous revision">‹</button>
        <span class="position" id="position">1 / 1</span>
        <button class="step" id="next" type="button" aria-label="Next revision">›</button>
      </div>
      <input id="timeline" type="range" min="0" max="0" value="0" step="1" aria-label="Choose document revision">
      <div class="bar-meta">
        <time id="bar-date"></time>
        <a id="commit" href="__REPO_URL__/commits/main/README.md" target="_blank" rel="noopener"><span class="commit-label">commit </span>↗</a>
      </div>
    </div>
  </footer>

  <script>
    const history = __HISTORY__;
    const range = document.getElementById("timeline");
    const article = document.getElementById("document");
    const previous = document.getElementById("previous");
    const next = document.getElementById("next");
    const diffPanel = document.getElementById("diff-panel");
    const diffToggle = document.getElementById("diff-toggle");
    const diffContent = document.getElementById("diff-content");
    const preferenceKey = "mesh-report.show-diff.v1";

    let showDiff = true;
    try {
      const saved = localStorage.getItem(preferenceKey);
      if (saved !== null) showDiff = saved === "true";
    } catch (_) {}

    function setDiffPreference(value) {
      showDiff = value;
      diffPanel.hidden = !showDiff;
      diffToggle.textContent = showDiff ? "Hide changes" : "Show changes";
      diffToggle.setAttribute("aria-pressed", String(showDiff));
      try { localStorage.setItem(preferenceKey, String(showDiff)); } catch (_) {}
    }

    function show(index) {
      const item = history[index];
      range.value = index;
      article.innerHTML = item.html;
      const revisionInfo = document.getElementById("revision-info");
      const title = article.querySelector("h1");
      if (title) {
        title.insertAdjacentElement("afterend", revisionInfo);
        revisionInfo.insertAdjacentElement("afterend", diffPanel);
      } else {
        article.prepend(revisionInfo);
        revisionInfo.after(diffPanel);
      }
      document.getElementById("position").textContent = (index + 1) + " / " + history.length;
      document.getElementById("revision-subject").textContent = item.subject;
      const date = item.date ? new Date(item.date) : null;
      const formatted = date && !Number.isNaN(date.valueOf())
        ? new Intl.DateTimeFormat(undefined, {dateStyle:"medium", timeStyle:"short"}).format(date)
        : "Undated revision";
      document.getElementById("revision-date").textContent = formatted;
      document.getElementById("bar-date").textContent = date && !Number.isNaN(date.valueOf())
        ? new Intl.DateTimeFormat(undefined, {day:"numeric", month:"short", year:"numeric"}).format(date)
        : "—";
      document.getElementById("commit").href = item.url;
      diffContent.innerHTML = item.diff_html;
      const counts = document.getElementById("diff-counts");
      counts.innerHTML = item.additions || item.deletions
        ? '<span class="plus">+' + item.additions + '</span> <span class="minus">−' + item.deletions + '</span>'
        : "";
      previous.disabled = index === 0;
      next.disabled = index === history.length - 1;
    }

    range.max = Math.max(0, history.length - 1);
    range.addEventListener("input", () => show(Number(range.value)));
    previous.addEventListener("click", () => show(Math.max(0, Number(range.value) - 1)));
    next.addEventListener("click", () => show(Math.min(history.length - 1, Number(range.value) + 1)));
    diffToggle.addEventListener("click", () => setDiffPreference(!showDiff));
    document.addEventListener("keydown", event => {
      if (event.target === range || ["INPUT","TEXTAREA","SELECT","BUTTON","A"].includes(event.target.tagName)) return;
      if (event.key === "ArrowLeft") { event.preventDefault(); previous.click(); }
      if (event.key === "ArrowRight") { event.preventDefault(); next.click(); }
    });

    setDiffPreference(showDiff);
    show(history.length - 1);
  </script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
