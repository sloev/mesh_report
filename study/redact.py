"""Remove names and other identifying details from a post before it is labelled.

It catches known usernames and fixed patterns. It cannot catch everything, such as
nicknames, real names, or places, so a second check is still needed.
"""
import re
import unicodedata

BOX = "█" * 6  # always the same length, so it says nothing about the name

PATTERNS = [
    r"^\s*>.*$",                                             # quoted lines
    r"https?://\S+|\bwww\.\S+",                              # links
    r"[\w.+-]+\s?(?:@|\(at\)|\[at\])\s?[\w-]+(?:\s?(?:\.|\(dot\)|\[dot\])\s?[\w-]+)+",  # email
    r"\b[0-9a-f]{12,128}\b(?:\.{3}|…)?",                     # identity hashes
    r"(?<!\w)@[\w.-]*\w",                                    # mentions
    r"(?<!\w)u/[\w-]+",                                      # Reddit names
    r"(?<![\w.])\+?\d[\d ()-]{7,}\d(?![\w.])",               # phone numbers
    r"\b\d{1,2}:\d{2}(?::\d{2})?\s?(?:[ap]m)?\b",            # clock times
    r"\b-?\d{1,3}\.\d{4,}\s*,\s*-?\d{1,3}\.\d{4,}\b",        # coordinates
    r"\b(?=[A-Z0-9]*\d)[A-Z]{1,2}\d[A-Z]{2,4}\b|\b\d[A-Z]{1,2}\d[A-Z]{1,4}\b",  # radio call signs
]
SIGN_OFF = re.compile(r"(?im)^(\s*(?:cheers|regards|best|thanks|thank you|br|/|--|~|—)[ ,!.-]*)\n?\s*(\S+(?: \S+)?)\s*\Z")


def name_pattern(name: str) -> str:
    """Match a name with any case and with spaces, dots, dashes or nothing between its parts."""
    parts = re.findall(r"[^\W_]+", re.sub(r"(?<=[a-z])(?=[A-Z])|(?<=[^\W\d_])(?=\d)|(?<=\d)(?=[^\W\d_])", " ", name))
    return r"(?<![^\W_])" + r"[\s._-]*".join(map(re.escape, parts)) + r"(?![^\W_])" if parts else r"(?!)"


def redact(text: str, names: list[str]) -> str:
    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"[\u200b-\u200f\u2060\ufeff]", "", text)  # invisible characters that split names
    for pattern in PATTERNS:
        text = re.sub(pattern, BOX, text, flags=re.M if r"[A-Z]{1,2}\d" in pattern else re.M | re.I)
    for name in sorted(set(names), key=len, reverse=True):
        text = re.sub(name_pattern(name), BOX, text, flags=re.I)
    return SIGN_OFF.sub(lambda m: f"{m[1]}\n{BOX}", text)
