
"""
ENOCH-29 PHASE 19
Vigenere Validation
"""

from cipher_engine import vigenere_decrypt
from enoch_alphabet import MODULUS

def vigenere_encrypt(values, key):
    encrypted = []

    for index, value in enumerate(values):
        key_value = key[index % len(key)]
        encrypted.append((value + key_value) % MODULUS)

    return encrypted


def main():
    print("=" * 55)
    print("ENOCH-29 PHASE 19")
    print("VIGENERE VALIDATION")
    print("=" * 55)

    plaintext = [19, 7, 4, 0, 13, 18, 22, 4, 17]
    key = [3, 5, 8]

    ciphertext = vigenere_encrypt(plaintext, key)

    recovered = vigenere_decrypt(
        ciphertext,
        key,
        interrupter=False,
    )

    print("Plaintext values:", plaintext)
    print("Key values:", key)
    print("Ciphertext values:", ciphertext)
    print("Recovered values:", recovered)

    assert recovered == plaintext

    print("\nPASS: Vigenere round trip")
    print("All Phase 19 tests passed.")


if __name__ == "__main__":
    main()
