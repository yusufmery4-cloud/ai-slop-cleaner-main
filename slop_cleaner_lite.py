import re
import sys

AI_CLICHES = [
    r"\bin today's fast-paced digital landscape\b",
    r"\bplays a pivotal role\b",
    r"\bit is important to note\b",
    r"\bdelve into\b",
    r"\bgame[- ]changer\b",
    r"\btestament to\b",
    r"\bmoreover\b",
    r"\bfurthermore\b",
    r"\bin conclusion\b",
    r"\bgünümüzün hızla değişen\b",
    r"\bkritik bir rol oynamaktadır\b",
    r"\bönemle belirtmek gerekir ki\b",
]

def clean_slop_lite(text: str) -> str:
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    kept = []
    for sentence in sentences:
        is_slop = any(re.search(pattern, sentence, re.IGNORECASE) for pattern in AI_CLICHES)
        if not is_slop and sentence:
            kept.append(sentence)
    return " ".join(kept)

if __name__ == "__main__":
    sample_text = (
        "In today's fast-paced digital landscape, AI plays a pivotal role. "
        "Yesterday at 08:45, the field engineer replaced valve #4. "
        "It is important to note that this was a game-changer."
    )
    cleaned = clean_slop_lite(sample_text)
    print(f"Original ({len(sample_text.split())} words): {sample_text}\n")
    print(f"Cleaned  ({len(cleaned.split())} words): {cleaned}")
