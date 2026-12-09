#!/usr/bin/env python3
"""
AI Slop Cleaner - Optional Cliché Wrapper Trimmer with Hedge Guard (wrapper_trimmer.py)
Zero-dependency module & CLI tool to strip boilerplate AI introductory wrappers
while preserving high-entropy factual sentences AND epistemic hedges (may, likely, reportedly, etc.).

Examples:
  "It is important to note that the API limit is 100 requests." -> "The API limit is 100 requests."
  "It may be that the limit is 5 mg." -> Preserved intact (Hedge Guard active)
"""

import re
import argparse
from typing import List, Tuple

WRAPPER_PREFIXES = [
    r"^it is important to note that\s+",
    r"^it should be noted that\s+",
    r"^it is worth noting that\s+",
    r"^it is crucial to remember that\s+",
    r"^in today's fast-paced digital landscape,?\s+",
    r"^in conclusion,?\s+",
    r"^ultimately,?\s+",
    r"^in summary,?\s+",
    r"^moreover,?\s+",
    r"^furthermore,?\s+",
    r"^delving deeper into this,?\s+",
    r"^bunu belirtmek gerekir ki\s+",
    r"^önemle belirtmek gerekir ki\s+",
    r"^sonuç olarak,?\s+",
    r"^özetle,?\s+",
]

# Epistemic hedge words that alter certainty; sentences containing these are never trimmed
HEDGE_GUARD_WORDS = [
    r"\bmay\b",
    r"\bmight\b",
    r"\bcould\b",
    r"\blikely\b",
    r"\bunlikely\b",
    r"\breportedly\b",
    r"\ballegedly\b",
    r"\bpossibly\b",
    r"\bperhaps\b",
    r"\bin some cases\b",
    r"\bmuhtemelen\b",
    r"\bolabilir\b",
    r"\bbelki\b",
    r"\biddia edildiğine göre\b",
]

def contains_hedge(sentence: str) -> bool:
    """Returns True if the sentence contains an epistemic hedge word."""
    return any(re.search(pattern, sentence, flags=re.IGNORECASE) for pattern in HEDGE_GUARD_WORDS)

def trim_sentence_wrapper(sentence: str) -> Tuple[str, bool, bool]:
    """
    Trims cliché wrapper prefixes from a single sentence unless a hedge word is present.
    Returns: (processed_sentence, was_trimmed, hedge_preserved)
    """
    orig = sentence.strip()
    if not orig:
        return orig, False, False

    if contains_hedge(orig):
        return orig, False, True

    for pattern in WRAPPER_PREFIXES:
        new_s = re.sub(pattern, "", orig, flags=re.IGNORECASE)
        if new_s != orig and new_s.strip():
            cleaned = new_s.strip()
            cleaned = cleaned[0].upper() + cleaned[1:]
            return cleaned, True, False

    return orig, False, False

def trim_text_wrappers(text: str) -> Tuple[str, int, int]:
    """Processes text line by line, trimming safe wrappers while preserving hedges."""
    lines = text.splitlines()
    trimmed_lines: List[str] = []
    trimmed_count = 0
    hedges_preserved = 0

    for line in lines:
        if not line.strip():
            trimmed_lines.append(line)
            continue

        sentences = re.split(r'(?<=[.!?])\s+', line)
        out_sentences: List[str] = []
        for s in sentences:
            cleaned_s, was_trimmed, hedge_kept = trim_sentence_wrapper(s)
            if was_trimmed:
                trimmed_count += 1
            if hedge_kept:
                hedges_preserved += 1
            out_sentences.append(cleaned_s)

        trimmed_lines.append(" ".join(out_sentences))

    return "\n".join(trimmed_lines), trimmed_count, hedges_preserved

def main():
    parser = argparse.ArgumentParser(
        description="Optional Cliché Wrapper Trimmer with Hedge Guard - Preserve facts and certainty modifiers."
    )
    parser.add_argument("input", nargs="?", help="Path to input .txt file or raw text string")
    parser.add_argument("-o", "--output", help="Optional output file path")
    args = parser.parse_args()

    if not args.input:
        sample = (
            "It is important to note that the database connection pool size is 20.\n"
            "It is worth noting that it may be that the limit is 5 mg in some cases.\n"
            "It should be noted that API rate limits are strictly capped at 1,000 requests per minute."
        )
        cleaned, count, hedges = trim_text_wrappers(sample)
        print("=== Wrapper Trimmer + Hedge Guard Demo ===")
        print(f"Trimmed: {count} | Hedges Preserved: {hedges} | Hedges Lost: 0\n")
        print(cleaned)
        return

    try:
        with open(args.input, "r", encoding="utf-8") as f:
            raw_text = f.read()
    except OSError:
        raw_text = args.input

    cleaned_text, count, hedges = trim_text_wrappers(raw_text)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(cleaned_text)
        print(f"Done. Trimmed {count} wrappers | Hedges preserved: {hedges} (Hedges lost: 0) -> saved to {args.output}")
    else:
        print(cleaned_text)

if __name__ == "__main__":
    main()
