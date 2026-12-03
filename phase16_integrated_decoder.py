
"""
ENOCH-29 PHASE 16
Integrated Mystery Decoder

Experimental research tool.
Results are candidates, not verified decryptions.
"""

import argparse
import csv

from enoch_alphabet import (
    GP_ALPHABET,
    MODULUS,
    TOKEN_TO_VALUE,
    decode_values,
)

from cipher_engine import (
    atbash,
    caesar,
    affine_decrypt,
    fibonacci_decrypt,
    render,
)

from language_scoring import score_candidate


def parse_tokens(text):
    """Parse space-separated Gematria Primus tokens."""
    tokens = text.upper().split()

    invalid = [token for token in tokens if token not in TOKEN_TO_VALUE]

    if invalid:
        raise ValueError(f"Unknown tokens: {invalid}")

    return [TOKEN_TO_VALUE[token] for token in tokens]


def candidate_score(text):
    """Score a rendered candidate using the existing scoring module."""
    result = score_candidate(text)

    if isinstance(result, dict):
        return result.get("combined", 0)

    return float(result)


def generate_candidates(values):
    candidates = []

    def add_candidate(method, decoded_values):
        text = render(decoded_values)
        candidates.append({
            "method": method,
            "text": text,
            "score": candidate_score(text),
        })

    add_candidate("Original", values)
    add_candidate("Atbash", atbash(values))

    for shift in range(1, MODULUS):
        add_candidate(
            f"Caesar shift {shift}",
            caesar(values, shift),
        )

    for multiplier in range(1, MODULUS):
        if __import__("math").gcd(multiplier, MODULUS) != 1:
            continue

        for offset in range(MODULUS):
            add_candidate(
                f"Affine a={multiplier}, b={offset}",
                affine_decrypt(values, multiplier, offset),
            )

    add_candidate(
        "Experimental Fibonacci",
        fibonacci_decrypt(values),
    )

    return sorted(
        candidates,
        key=lambda item: item["score"],
        reverse=True,
    )


def export_candidates(candidates, filename):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["rank", "method", "score", "text"],
        )

        writer.writeheader()

        for rank, candidate in enumerate(candidates, start=1):
            writer.writerow({
                "rank": rank,
                **candidate,
            })


def main():
    parser = argparse.ArgumentParser(
        description="ENOCH-29 Integrated Mystery Decoder"
    )

    parser.add_argument(
        "--tokens",
        required=True,
        help='Space-separated GP tokens, such as "F U TH O R"',
    )

    parser.add_argument(
        "--top",
        type=int,
        default=10,
    )

    args = parser.parse_args()

    values = parse_tokens(args.tokens)
    candidates = generate_candidates(values)

    print("=" * 55)
    print("ENOCH-29 PHASE 16")
    print("INTEGRATED MYSTERY DECODER")
    print("=" * 55)

    print(f"Alphabet size: {MODULUS}")
    print(f"Input tokens: {len(values)}")
    print(f"Candidates tested: {len(candidates)}")

    print("\nTOP CANDIDATES")

    for rank, candidate in enumerate(candidates[:args.top], start=1):
        print(f"\nRANK {rank}")
        print(f"Method: {candidate['method']}")
        print(f"Score: {candidate['score']}")
        print(f"Result: {candidate['text']}")

    export_candidates(candidates, "phase16_candidates.csv")

    print("\nCSV exported: phase16_candidates.csv")
    print("Phase 16 complete.")
    print("Candidate rankings are not proof of decryption.")


if __name__ == "__main__":
    main()
