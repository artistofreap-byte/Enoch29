
"""
ENOCH-29 MYSTERY TEXT LAB
Gematria Primus experimental decoder.
"""

import math
import argparse

from enoch_alphabet import GP_ALPHABET, MODULUS, TOKEN_TO_VALUE, decode_values


def parse_tokens(text):
    """Convert space-separated GP tokens into numbers."""
    tokens = text.upper().split()

    if not tokens:
        raise ValueError("No tokens provided.")

    invalid = [token for token in tokens if token not in TOKEN_TO_VALUE]

    if invalid:
        raise ValueError(f"Unknown tokens: {invalid}")

    return [TOKEN_TO_VALUE[token] for token in tokens]


def affine_decrypt(values, multiplier, offset):
    """Decrypt an affine substitution modulo 29."""
    if math.gcd(multiplier, MODULUS) != 1:
        raise ValueError("Invalid multiplier.")

    inverse = pow(multiplier, -1, MODULUS)

    return [
        (inverse * (value - offset)) % MODULUS
        for value in values
    ]


def score_text(text):
    """Basic English-pattern ranking."""
    patterns = [
        "THE", "AND", "THAT", "THIS",
        "WITH", "FROM", "TRUTH", "BOOK",
        "KNOW", "HAVE", "FOR", "YOU"
    ]

    return sum(text.count(word) * len(word) for word in patterns)


def analyze(text, top=10):
    values = parse_tokens(text)
    candidates = []

    for reversed_input in (False, True):
        source = list(reversed(values)) if reversed_input else values

        for multiplier in range(1, MODULUS):
            if math.gcd(multiplier, MODULUS) != 1:
                continue

            for offset in range(MODULUS):
                decoded = affine_decrypt(
                    source,
                    multiplier,
                    offset
                )

                tokens = decode_values(decoded)
                result = "".join(tokens)

                candidates.append({
                    "score": score_text(result),
                    "multiplier": multiplier,
                    "offset": offset,
                    "reversed": reversed_input,
                    "result": result
                })

    candidates.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    print("=" * 55)
    print("ENOCH-29 MYSTERY TEXT LAB")
    print("=" * 55)
    print("Alphabet size:", MODULUS)
    print("Input tokens:", len(values))
    print("Candidates tested:", len(candidates))

    for rank, candidate in enumerate(candidates[:top], 1):
        print(f"\nRANK {rank}")
        print("Score:", candidate["score"])
        print("Multiplier:", candidate["multiplier"])
        print("Offset:", candidate["offset"])
        print("Reversed:", candidate["reversed"])
        print("Result:", candidate["result"])

    print("\nCandidate ranking is not proof of a valid decode.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tokens", required=True)
    parser.add_argument("--top", type=int, default=10)

    args = parser.parse_args()

    if args.top < 1:
        parser.error("--top must be at least 1.")

    analyze(args.tokens, args.top)


if __name__ == "__main__":
    main()
