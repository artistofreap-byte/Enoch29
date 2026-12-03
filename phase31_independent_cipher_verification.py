
"""
ENOCH-29 — PHASE 31
INDEPENDENT CRYPTOGRAPHY VERIFICATION

Researcher: Tiffany J. Mathias Bowman

Independent implementations using modular arithmetic.
No ENOCH-29 modules are imported.

Test data is artificial and is not authentic Liber Primus text.
"""

from math import gcd
from pathlib import Path
import json

MODULUS = 29

TEST_PLAINTEXT = [19, 7, 4, 0, 13, 18, 22, 4, 17]


def validate_values(values):
    if not all(
        isinstance(value, int) and 0 <= value < MODULUS
        for value in values
    ):
        raise ValueError("All values must be integers from 0 to 28.")


def atbash(values):
    validate_values(values)
    return [(MODULUS - 1 - value) % MODULUS for value in values]


def caesar_encrypt(values, shift):
    validate_values(values)
    return [(value + shift) % MODULUS for value in values]


def caesar_decrypt(values, shift):
    validate_values(values)
    return [(value - shift) % MODULUS for value in values]


def affine_encrypt(values, multiplier, offset):
    validate_values(values)

    if gcd(multiplier, MODULUS) != 1:
        raise ValueError("Multiplier must be invertible modulo 29.")

    return [
        (multiplier * value + offset) % MODULUS
        for value in values
    ]


def affine_decrypt(values, multiplier, offset):
    validate_values(values)

    if gcd(multiplier, MODULUS) != 1:
        raise ValueError("Multiplier must be invertible modulo 29.")

    inverse = pow(multiplier, -1, MODULUS)

    return [
        (inverse * (value - offset)) % MODULUS
        for value in values
    ]


def vigenere_encrypt(values, key):
    validate_values(values)
    validate_values(key)

    if not key:
        raise ValueError("Key cannot be empty.")

    return [
        (value + key[index % len(key)]) % MODULUS
        for index, value in enumerate(values)
    ]


def vigenere_decrypt(values, key):
    validate_values(values)
    validate_values(key)

    if not key:
        raise ValueError("Key cannot be empty.")

    return [
        (value - key[index % len(key)]) % MODULUS
        for index, value in enumerate(values)
    ]


def run_tests():
    print("=" * 60)
    print("ENOCH-29 — PHASE 31")
    print("INDEPENDENT CRYPTOGRAPHY VERIFICATION")
    print("=" * 60)

    plaintext = TEST_PLAINTEXT
    key = [3, 5, 8]

    results = {}

    # Atbash
    encrypted = atbash(plaintext)
    decrypted = atbash(encrypted)
    results["atbash_round_trip"] = decrypted == plaintext

    # Caesar
    encrypted = caesar_encrypt(plaintext, 7)
    decrypted = caesar_decrypt(encrypted, 7)
    results["caesar_round_trip"] = decrypted == plaintext

    # Affine
    encrypted = affine_encrypt(plaintext, 5, 9)
    decrypted = affine_decrypt(encrypted, 5, 9)
    results["affine_round_trip"] = decrypted == plaintext

    # Vigenere
    encrypted = vigenere_encrypt(plaintext, key)
    decrypted = vigenere_decrypt(encrypted, key)
    results["vigenere_round_trip"] = decrypted == plaintext

    # Validate rejection of a non-invertible affine multiplier.
    try:
        affine_encrypt(plaintext, 29, 9)
        results["invalid_affine_key_rejected"] = False
    except ValueError:
        results["invalid_affine_key_rejected"] = True

    # Validate rejection of an empty Vigenere key.
    try:
        vigenere_encrypt(plaintext, [])
        results["empty_vigenere_key_rejected"] = False
    except ValueError:
        results["empty_vigenere_key_rejected"] = True

    print("\nTEST PLAINTEXT")
    print(plaintext)

    print("\nVERIFICATION RESULTS")
    print("-" * 60)

    for name, passed in results.items():
        print(f"{'PASS' if passed else 'FAIL'}: {name}")

    passed_count = sum(results.values())
    total_count = len(results)

    output = {
        "project": "ENOCH-29",
        "phase": 31,
        "researcher": "Tiffany J. Mathias Bowman",
        "alphabet_modulus": MODULUS,
        "test_data": "Artificial test values; not authentic Liber Primus text",
        "plaintext": plaintext,
        "test_key": key,
        "checks": results,
        "passed": passed_count,
        "total": total_count,
        "all_checks_passed": all(results.values()),
        "historical_cipher_verified": False
    }

    output_path = (
        Path(__file__).resolve().parent
        / "phase31_independent_cipher_verification.json"
    )

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(output, file, indent=4)

    print("\nSUMMARY")
    print("-" * 60)
    print(f"Checks passed: {passed_count}/{total_count}")
    print("All checks passed:", all(results.values()))
    print("Exported:", output_path.name)
    print("=" * 60)


if __name__ == "__main__":
    run_tests()
