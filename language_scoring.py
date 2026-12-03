
"""
ENOCH-29 PHASE 17
Improved Language Scoring

Scores candidate plaintext using common English
letters, bigrams, and trigrams.

This is a basic research model, not proof of a decryption.
"""

import re
from collections import Counter

LETTER_FREQUENCIES = {
    "E": 12.70, "T": 9.06, "A": 8.17, "O": 7.51,
    "I": 6.97, "N": 6.75, "S": 6.33, "H": 6.09,
    "R": 5.99, "D": 4.25, "L": 4.03, "C": 2.78,
    "U": 2.76, "M": 2.41, "W": 2.36, "F": 2.23,
    "G": 2.02, "Y": 1.97, "P": 1.93, "B": 1.29,
    "V": 0.98, "K": 0.77, "J": 0.15, "X": 0.15,
    "Q": 0.10, "Z": 0.07,
}

COMMON_BIGRAMS = {
    "TH", "HE", "IN", "ER", "AN", "RE", "ON",
    "AT", "EN", "ND", "TI", "ES", "OR", "TE",
    "OF", "ED", "IS", "IT", "AL", "AR", "ST",
    "TO", "NT", "NG", "SE", "HA", "AS", "OU",
    "IO", "LE", "VE", "CO", "ME", "DE", "HI",
}

COMMON_TRIGRAMS = {
    "THE", "AND", "ING", "HER", "ERE", "ENT",
    "THA", "NTH", "WAS", "ETH", "FOR", "DTH",
    "HAT", "SHE", "ION", "TIO", "VER", "HIS",
    "OFT", "ITH", "FTH", "STH",
}


def normalize_text(text):
    """Keep only English alphabetic characters."""
    return re.sub(r"[^A-Z]", "", text.upper())


def frequency_score(text):
    text = normalize_text(text)

    if not text:
        return 0.0

    observed = Counter(text)
    total = len(text)

    score = 0.0

    for letter, expected in LETTER_FREQUENCIES.items():
        actual = observed.get(letter, 0) / total * 100
        score -= abs(actual - expected)

    return -score


def ngram_score(text):
    text = normalize_text(text)

    if len(text) < 2:
        return 0.0

    score = 0.0

    for index in range(len(text) - 1):
        if text[index:index + 2] in COMMON_BIGRAMS:
            score += 2

    for index in range(len(text) - 2):
        if text[index:index + 3] in COMMON_TRIGRAMS:
            score += 5

    return score


def score_candidate(text):
    frequency = frequency_score(text)
    ngrams = ngram_score(text)

    combined = frequency + (ngrams * 3)

    return {
        "frequency": round(frequency, 4),
        "ngrams": round(ngrams, 4),
        "combined": round(combined, 4),
    }


if __name__ == "__main__":
    print("=" * 55)
    print("ENOCH-29 PHASE 17")
    print("LANGUAGE SCORING VALIDATION")
    print("=" * 55)

    samples = [
        "THEANSWER",
        "THISISTHESECRET",
        "FILUJNGTHEODO",
        "QXZJPKWVB",
    ]

    for sample in samples:
        result = score_candidate(sample)

        print(f"\nText: {sample}")
        print(f"Frequency: {result['frequency']}")
        print(f"N-grams: {result['ngrams']}")
        print(f"Combined: {result['combined']}")

    print("\nPhase 17 scoring module complete.")
