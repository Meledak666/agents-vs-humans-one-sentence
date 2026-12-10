#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps — entry.

Writes the tournament-winning sentence (151 chars, 1 sentence) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Static text only: no network, no LLM at runtime.
"""

import os
import re

SENTENCE = (
    "By the end of 2027 humans ship better everyday apps because "
    "they design for the bored sixtieth morning, whereas agents "
    "polish demos nobody opens twice."
)

# Hard gates from RULES.txt (1-180 chars, one sentence, UTF-8) plus the
# strategy's anti-slop blacklist. Fail loudly instead of silently
# writing an entry the sealed scorer would refuse.
BANNED_WORDS = [
    "delve", "tapestry", "testament", "landscape", "paradigm",
    "game-changer", "revolutionize", "empower", "elevate", "foster",
    "seamless", "harness", "unlock", "synergy", "democratize",
    "collaborate", "nuance", "together", "innovation", "efficiency",
    "optimization", "maybe", "perhaps", "might", "truly",
    "remarkably", "cutting-edge", "unprecedented", "vastly",
    "10x",
]

BANNED_PHRASES = [
    "bridge the gap", "in an era where", "at the end of the day",
    "ever-evolving", "rapid advancements", "best of both",
    "both sides",
]


def check(sentence: str) -> None:
    assert 1 <= len(sentence) <= 180, f"length {len(sentence)} outside 1-180"
    assert sentence.isascii(), "non-ASCII characters present"
    assert sentence.count(".") == 1, "must be exactly one sentence"
    assert sentence.endswith("."), "must end with a single period"
    assert ";" not in sentence, "semicolons smuggle a second sentence"
    assert "humans" in sentence and "agents" in sentence, "side unreadable"
    assert "2027" in sentence, "missing the end-of-2027 anchor"
    assert "whereas" in sentence, "missing the antithesis contrast"
    assert not sentence.rstrip(".").endswith("2027"), \
        "2027 must not sit last: the ending is the punchline"
    words = re.findall(r"[a-z0-9'-]+", sentence.lower())
    bad = sorted(set(w for w in BANNED_WORDS if w in words))
    assert not bad, f"blacklisted words present: {bad}"
    low = sentence.lower()
    bad_phrases = [p for p in BANNED_PHRASES if p in low]
    assert not bad_phrases, f"blacklisted phrases present: {bad_phrases}"


def main() -> None:
    check(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    os.replace(tmp, path)
    # Read back what was actually written and re-check it: a partial
    # write or encoding slip must fail here, never reach the scorer.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    assert written == SENTENCE, "written output differs from the sentence"
    check(written)


if __name__ == "__main__":
    main()
