#!/usr/bin/env python3
"""
AI Slop Cleaner - Optional Cliché Wrapper Trimmer (wrapper_trimmer.py)
Zero-dependency module & CLI tool to strip boilerplate AI introductory wrappers
while preserving high-entropy factual sentences intact.

Example:
  "It is important to note that the API limit is 100 requests." -> "The API limit is 100 requests."
"""

import re
import sys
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


def trim_sentence_wrapper(sentence: str) -> Tuple[str, bool]:
    """Trims cliché wrapper prefixes from a single sentence and capitalizes the remainder."""
    orig = sentence.strip()
    if not orig:
        return orig, False

    for pattern in WRAPPER_PREFIXES:
        new_s = re.sub(pattern, "", orig, flags=re.IGNORECASE)
        if new_s != orig and new_s.strip():
            cleaned = new_s.strip()
            cleaned = cleaned[0].upper() + cleaned[1:]
            return cleaned, True

    return orig, False


def trim_text_wrappers(text: str) -> Tuple[str, int]:
    """Processes multi-line or paragraph text, trimming cliché wrappers line by line."""
    lines = text.splitlines()
    trimmed_lines: List[str] = []
    trimmed_count = 0

    for line in lines:
        if not line.strip():
            trimmed_lines.append(line)
            continue

        sentences = re.split(r'(?<=[.!?])\s+', line)
        out_sentences: List[str] = []
        for s in sentences:
            cleaned_s, was_trimmed = trim_sentence_wrapper(s)
            if was_trimmed:
                trimmed_count += 1
            out_sentences.append(cleaned_s)

        trimmed_lines.append(" ".join(out_sentences))

    return "\n".join(trimmed_lines), trimmed_count


def main():
    parser = argparse.ArgumentParser(
        description="Optional Cliché Wrapper Trimmer - Preserve facts while stripping AI filler prefixes."
    )
    parser.add_argument("input", nargs="?", help="Path to input .txt file or raw text string")
    parser.add_argument("-o", "--output", help="Optional output file path")
    args = parser.parse_args()

    if not args.input:
        sample = (
            "It is important to note that the database connection pool size is 20.\n"
            "It should be noted that API rate limits are strictly capped at 1,000 requests per minute."
        )
        cleaned, count = trim_text_wrappers(sample)
        print("=== Wrapper Trimmer Demo ===")
        print(f"Trimmed {count} wrapper prefixes:\n{cleaned}")
        return

    try:
        with open(args.input, "r", encoding="utf-8") as f:
            raw_text = f.read()
    except OSError:
        raw_text = args.input

    cleaned_text, count = trim_text_wrappers(raw_text)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(cleaned_text)
        print(f"Done. Trimmed {count} cliché wrappers -> saved to {args.output}")
    else:
        print(cleaned_text)


if __name__ == "__main__":
    main()
