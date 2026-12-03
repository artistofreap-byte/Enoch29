
"""
ENOCH-29 PHASE 18
Cipher Engine Validation
"""

from cipher_engine import (
    atbash,
    caesar,
    affine_decrypt,
)

from enoch_alphabet import MODULUS


def run_tests():
    print("=" * 55)
    print("ENOCH-29 PHASE 18")
    print("CIPHER ENGINE VALIDATION")
    print("=" * 55)

    original = [0, 1, 5, 10, 20, 28]

    # Atbash is its own inverse.
    atbash_result = atbash(atbash(original))
    assert atbash_result == original
    print("PASS: Atbash round trip")

    # Caesar shift followed by the opposite shift.
    shifted = caesar(original, 7)
    restored = caesar(shifted, -7)
    assert restored == original
    print("PASS: Caesar round trip")

    # Affine decryption should reverse an affine encryption.
    multiplier = 3
    offset = 4

    encrypted = [
        (multiplier * value + offset) % MODULUS
        for value in original
    ]

    restored = affine_decrypt(
        encrypted,
        multiplier,
        offset,
    )

    assert restored == original
    print("PASS: Affine round trip")

    print("\nAll Phase 18 tests passed.")


if __name__ == "__main__":
    run_tests()
