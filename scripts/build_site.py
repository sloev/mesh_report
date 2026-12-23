#!/usr/bin/env python3
"""Build a self-contained, responsive README reader with an interactive Git timeline."""
from __future__ import annotations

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


def readme_history() -> list[dict[str, str]]:
    # --follow keeps the timeline useful if README.md is renamed later.
    raw = git("log", "--follow", "--reverse", "--format=%H%x1f%aI%x1f%an%x1f%s", "--", "README.md")
    entries = []
    for line in raw.splitlines():
        if not line:
            continue
        sha, authored_at, author, subject = line.split("\x1f", 3)
        try:
            source = git("show", f"{sha}:README.md")
        except subprocess.CalledProcessError:
            continue
        rendered = markdown.markdown(
            source,
            extensions=["extra", "toc", "sane_lists", "smarty"],
            output_format="html5",
        )
        entries.append({
            "sha": sha,
            "short_sha": sha[:7],
            "date": authored_at,
            "author": author,
            "subject": subject,
            "html": rendered,
            "url": f"{REPO_URL}/commit/{sha}",
        })
    if not entries:
        source = README.read_text(encoding="utf-8")
        rendered = markdown.markdown(source, extensions=["extra", "toc", "sane_lists"])
        entries.append({
            "sha": "working-tree",
            "short_sha": "working",
            "date": "",
            "author": "Working tree",
            "subject": "Current README",
            "html": rendered,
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
  <meta name="theme-color" content="#101713">
  <meta name="description" content="A long-form investigation into Reticulum, its architecture, ecosystem and community.">
  <title>A Protocol Built to Survive Everything Except Its Own Community</title>
  <style>
    :root{color-scheme:dark;--bg:#101713;--panel:#17211b;--panel2:#1d2a22;--ink:#e8eee8;--muted:#9eada1;--line:#304237;--accent:#b9ef83;--accent2:#7cc9a2;--measure:760px}
    *{box-sizing:border-box}
    html{scroll-behavior:smooth}
    body{margin:0;background:radial-gradient(ellipse at 50% -18%,#284032 0,transparent 48%),var(--bg);color:var(--ink);font:16px/1.72 ui-serif,Georgia,Cambria,"Times New Roman",serif}
    a{color:var(--accent2);text-decoration-thickness:1px;text-underline-offset:3px}
    a:hover{color:var(--accent)}
    .topbar{max-width:1160px;margin:auto;padding:22px 28px;display:flex;justify-content:space-between;align-items:center;gap:16px;font:600 12px/1.2 ui-sans-serif,system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
    .brand{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none}
    .mark{width:25px;height:25px;border:1px solid var(--accent);border-radius:50%;display:grid;place-items:center;color:var(--accent);font-size:13px}
    .topbar a:last-child{letter-spacing:.04em;text-transform:none}
    .hero{max-width:900px;margin:66px auto 42px;padding:0 28px;text-align:center}
    .eyebrow{font:700 11px/1.4 ui-sans-serif,system-ui,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:var(--accent);margin-bottom:22px}
    h1{font-size:clamp(2.5rem,7vw,5.25rem);line-height:1.02;letter-spacing:-.055em;font-weight:600;max-width:880px;margin:0 auto 22px}
    .dek{font-size:clamp(1.05rem,2.1vw,1.35rem);line-height:1.5;color:#bdc9bf;max-width:690px;margin:0 auto}
    .rule{height:1px;max-width:1160px;margin:0 auto;background:linear-gradient(90deg,transparent,var(--line),transparent)}
    .timeline-wrap{position:sticky;top:0;z-index:5;background:rgba(16,23,19,.94);backdrop-filter:blur(16px);border-bottom:1px solid var(--line)}
    .timeline{max-width:900px;margin:auto;padding:15px 28px 13px;font:13px/1.4 ui-sans-serif,system-ui,sans-serif}
    .timeline-head{display:flex;justify-content:space-between;align-items:center;gap:14px;margin-bottom:8px}
    .timeline-label{font-weight:700;letter-spacing:.02em}
    .revision{color:var(--muted);font-variant-numeric:tabular-nums;white-space:nowrap}
    .controls{display:grid;grid-template-columns:40px 1fr 40px;gap:12px;align-items:center}
    button{font:inherit}
    .step{height:36px;border:1px solid var(--line);border-radius:10px;background:var(--panel);color:var(--ink);cursor:pointer;font-size:18px}
    .step:hover:not(:disabled){border-color:var(--accent);color:var(--accent)}
    .step:disabled{opacity:.35;cursor:not-allowed}
    input[type=range]{width:100%;accent-color:var(--accent);cursor:pointer}
    .range-labels{display:flex;justify-content:space-between;color:var(--muted);font-size:11px;margin:3px 52px 0}
    .meta{max-width:900px;margin:0 auto;padding:10px 28px 13px;display:flex;gap:9px 18px;flex-wrap:wrap;color:var(--muted);font:12px/1.4 ui-sans-serif,system-ui,sans-serif}
    .meta strong{color:var(--ink);font-weight:600}
    .meta a{color:var(--accent2)}
    main{max-width:var(--measure);padding:56px 28px 100px;margin:auto}
    article{overflow-wrap:anywhere}
    article h1{font-size:2.6rem;line-height:1.12;text-align:left;letter-spacing:-.04em;margin:0 0 1.5rem}
    article h2{font:650 clamp(1.55rem,3.8vw,2rem)/1.2 ui-sans-serif,system-ui,sans-serif;letter-spacing:-.035em;margin:3.1em 0 .8em;color:#f0f5ef}
    article h3{font:650 1.2rem/1.35 ui-sans-serif,system-ui,sans-serif;margin:2.2em 0 .55em;color:var(--accent)}
    article p,article li{color:#d2dbd3}
    article p{margin:1.1em 0}
    article li{padding-left:.25em;margin:.55em 0}
    article ul{padding-left:1.35em}
    article blockquote{margin:2em 0;padding:.3em 1.4em;border-left:2px solid var(--accent2);color:var(--muted)}
    article blockquote p{color:var(--muted)}
    article code{font: .88em ui-monospace,SFMono-Regular,Consolas,monospace;background:#202d24;padding:.15em .35em;border-radius:4px}
    article pre{overflow:auto;padding:18px;background:#0b100d;border:1px solid var(--line);border-radius:12px}
    article pre code{padding:0;background:none}
    article hr{border:0;border-top:1px solid var(--line);margin:3em 0}
    article strong{color:#f1f5f0}
    article em{color:#c5d9c8}
    .footer{max-width:var(--measure);padding:0 28px 55px;margin:auto;color:var(--muted);font:12px/1.6 ui-sans-serif,system-ui,sans-serif}
    .footer a{color:var(--muted)}
    @media(max-width:600px){.topbar{padding:17px 19px}.hero{margin:46px auto 32px;padding:0 21px}.timeline{padding:12px 16px 10px}.meta{padding:9px 17px 11px;gap:6px 12px}main{padding:38px 21px 70px}.controls{grid-template-columns:34px 1fr 34px;gap:8px}.step{height:34px}.range-labels{margin-left:42px;margin-right:42px}.hero h1{font-size:clamp(2.55rem,13vw,4rem)}}
    @media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
  </style>
</head>
<body>
  <header class="topbar">
    <a class="brand" href="__REPO_URL__"><span class="mark">M</span><span>Mesh Report / Field Notes</span></a>
    <a href="__REPO_URL__/commits/main/README.md">Source &amp; history ↗</a>
  </header>
  <section class="hero">
    <div class="eyebrow">Network culture · Protocols · Governance</div>
    <h1>A Protocol Built to Survive Everything Except Its Own Community</h1>
    <p class="dek">Inside Reticulum: the cryptography-first networking stack that can run without the internet—and the very human fight over who gets to steer it.</p>
  </section>
  <div class="rule"></div>
  <section class="timeline-wrap" aria-label="Document history">
    <div class="timeline">
      <div class="timeline-head"><span class="timeline-label">Read through time</span><span class="revision" id="revision">Revision 1 of 1</span></div>
      <div class="controls">
        <button class="step" id="previous" type="button" aria-label="Previous revision">‹</button>
        <input id="time" type="range" min="0" max="0" value="0" step="1" aria-label="README revision timeline">
        <button class="step" id="next" type="button" aria-label="Next revision">›</button>
      </div>
      <div class="range-labels"><span>First version</span><span>Latest version</span></div>
    </div>
    <div class="meta" aria-live="polite">
      <span id="date"></span><span>By <strong id="author"></strong></span><span id="subject"></span><a id="commit" href="__REPO_URL__/commits/main/README.md" target="_blank" rel="noopener">View commit ↗</a>
    </div>
  </section>
  <main><article id="document" aria-live="polite"></article></main>
  <footer class="footer">The timeline follows commits that changed <code>README.md</code>. Use the slider, arrow keys, or step buttons to move between saved versions. <a href="__REPO_URL__/commits/main/README.md">Browse the full Git history on GitHub ↗</a></footer>
  <script>
    const history = __HISTORY__;
    const range = document.getElementById('time');
    const article = document.getElementById('document');
    const previous = document.getElementById('previous');
    const next = document.getElementById('next');
    function show(index) {
      const item = history[index];
      range.value = index;
      article.innerHTML = item.html;
      document.getElementById('revision').textContent = 'Revision ' + (index + 1) + ' of ' + history.length;
      document.getElementById('date').textContent = item.date ? new Date(item.date).toLocaleString(undefined,{dateStyle:'medium',timeStyle:'short'}) : 'Uncommitted';
      document.getElementById('author').textContent = item.author;
      document.getElementById('subject').textContent = '“' + item.subject + '”';
      document.getElementById('commit').href = item.url;
      previous.disabled = index === 0;
      next.disabled = index === history.length - 1;
    }
    range.max = Math.max(0, history.length - 1);
    range.addEventListener('input', () => show(Number(range.value)));
    previous.addEventListener('click', () => show(Math.max(0, Number(range.value) - 1)));
    next.addEventListener('click', () => show(Math.min(history.length - 1, Number(range.value) + 1)));
    document.addEventListener('keydown', event => {
      if (event.target === range || ['INPUT','TEXTAREA','SELECT'].includes(event.target.tagName)) return;
      if (event.key === 'ArrowLeft') { event.preventDefault(); previous.click(); }
      if (event.key === 'ArrowRight') { event.preventDefault(); next.click(); }
    });
    show(history.length - 1);
  </script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
