"""Show what changed between two rendered revisions, inside the document.

The result is the new revision's HTML with added text in <ins> and removed text
in <del>. Blocks are matched first, then words within matching blocks.
"""
from __future__ import annotations

import re
from difflib import SequenceMatcher

VOID = {"img", "br", "hr", "input"}
CONTAINERS = {"div", "table", "thead", "tbody", "tr", "ul", "ol"}
TAG = re.compile(r"<(/?)([a-zA-Z][\w-]*)[^>]*?>")
# Footnote markers are kept whole, so their markup is never split.
NOTE = r'<sup id="fnref[^>]*>.*?</sup>|<a class="footnote-backref".*?</a>'
TOKEN = re.compile(rf"{NOTE}|<[^>]+>|\s+|[^\s<]+", re.S)


def key(fragment: str) -> str:
    """Compare footnotes by target: renumbering them is not an edit."""
    fragment = re.sub(r'<a class="footnote-backref".*?</a>', "", fragment, flags=re.S)
    fragment = re.sub(r'<sup id="fnref.*?href="([^"]*)".*?</sup>', r"[\1]", fragment, flags=re.S)
    return re.sub(r"\s+", " ", fragment.replace("&#160;", " ")).strip()


def blocks(source: str) -> list[str]:
    """Split well-formed HTML into its top-level elements."""
    out, depth, start = [], 0, 0
    for match in TAG.finditer(source):
        closing, name = match[1], match[2].lower()
        if name not in VOID:
            depth += -1 if closing else 1
        if depth == 0:
            out.append(source[start:match.end()].strip())
            start = match.end()
    if source[start:].strip():
        out.append(source[start:].strip())
    return out


def tag_name(block: str) -> str:
    match = TAG.match(block)
    return match[2].lower() if match else ""


def words(block: str) -> list[str]:
    return re.sub(r"<[^>]+>", " ", key(block)).split()


def is_tag(token: str) -> bool:
    return token.startswith("<") and not re.match(NOTE, token, re.S)


def mark(source: str, kind: str) -> str:
    """Wrap every run of text in <ins> or <del>, leaving the structure alone."""
    if kind == "del":
        # The same ids and link targets exist in the current text.
        source = re.sub(r' id="[^"]*"', "", source)
    out, run = [], []

    def flush() -> None:
        text = "".join(run)
        out.append(f"<{kind}>{text}</{kind}>" if text.strip() else text)
        run.clear()

    for token in TOKEN.findall(source):
        if is_tag(token):
            flush()
            out.append(token.replace("<img ", f'<img class="{kind}" ', 1))
        else:
            run.append(token)
    flush()
    return "".join(out)


def diff_words(old: str, new: str) -> str:
    before, after = TOKEN.findall(old), TOKEN.findall(new)
    codes = SequenceMatcher(None, [key(t) for t in before], [key(t) for t in after], autojunk=False).get_opcodes()
    merged: list[list] = []
    for index, (op, a1, a2, b1, b2) in enumerate(codes):
        tokens = after[b1:b2]
        # A word or two left between edits reads as noise, so fold it in.
        isolated = (op == "equal" and 0 < index < len(codes) - 1 and not any(map(is_tag, tokens))
                    and sum(1 for t in tokens if t.strip()) < 3)
        changed = op != "equal" or isolated
        if merged and changed and merged[-1][0]:
            merged[-1][2], merged[-1][4] = a2, b2
        else:
            merged.append([changed, a1, a2, b1, b2])
    out = []
    for changed, a1, a2, b1, b2 in merged:
        if changed:
            removed = "".join(t for t in before[a1:a2] if not is_tag(t))
            out.append(mark(removed, "del") + mark("".join(after[b1:b2]), "ins"))
        else:
            out.append("".join(after[b1:b2]))
    return "".join(out)


def diff_block(old: str, new: str) -> str:
    name = tag_name(new)
    if name not in CONTAINERS:
        return diff_words(old, new)
    opening = TAG.match(new)[0]
    old_inner = old[TAG.match(old).end():old.rindex("</")]
    new_inner = new[len(opening):new.rindex("</")]
    if name == "tr":
        before, after = blocks(old_inner), blocks(new_inner)
        if len(before) != len(after):
            return mark(old, "del") + mark(new, "ins")
        inner = "".join(b if key(a) == key(b) else diff_words(a, b) for a, b in zip(before, after))
    else:
        inner = diff_html(old_inner, new_inner)
    return f"{opening}{inner}</{name}>"


def similar(old: str, new: str) -> bool:
    name = tag_name(new)
    if tag_name(old) != name:
        return False
    if name in ("thead", "tbody"):
        return True
    return SequenceMatcher(None, words(old), words(new), autojunk=False).ratio() >= 0.5


def diff_html(old: str, new: str) -> str:
    before, after = blocks(old), blocks(new)
    matcher = SequenceMatcher(None, [key(b) for b in before], [key(b) for b in after], autojunk=False)
    out = []
    for op, a1, a2, b1, b2 in matcher.get_opcodes():
        if op == "equal":
            out += after[b1:b2]
            continue
        position = a1
        for block in after[b1:b2]:
            match = next((i for i in range(position, a2) if similar(before[i], block)), None)
            if match is None:
                out.append(mark(block, "ins"))
                continue
            out += [mark(b, "del") for b in before[position:match]]
            out.append(diff_block(before[match], block))
            position = match + 1
        out += [mark(b, "del") for b in before[position:a2]]
    return "\n".join(out)
