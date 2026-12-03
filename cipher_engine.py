
"""
ENOCH-29 CIPHER ENGINE
Phases 14–20

Research implementation of:
- Atbash
- Caesar
- Affine
- Vigenere
- Fibonacci stream
- Experimental calendar offsets

IMPORTANT:
These are mathematical cipher implementations.
Their inclusion does not establish that Cicada 3301
used these methods.
"""

from math import gcd

from enoch_alphabet import (
    MODULUS,
    TOKEN_TO_VALUE,
    decode_values,
)


# ============================================================
# INPUT VALIDATION
# ============================================================

def validate_values(values):
    """Validate a sequence of Gematria Primus values."""

    if not isinstance(values, (list, tuple)):
        raise TypeError("Values must be a list or tuple.")

    for value in values:
        if not isinstance(value, int):
            raise TypeError("Every value must be an integer.")

        if not 0 <= value < MODULUS:
            raise ValueError(
                f"Value {value} is outside the range 0–{MODULUS - 1}."
            )

    return list(values)


def validate_key(key):
    """Validate a nonempty numeric cipher key."""

    key = validate_values(key)

    if not key:
        raise ValueError("Cipher key cannot be empty.")

    return key


def validate_offset(offset):
    """Validate a nonnegative stream offset."""

    if not isinstance(offset, int) or offset < 0:
        raise ValueError("Offset must be a nonnegative integer.")

    return offset


# ============================================================
# ATBASH
# ============================================================

def atbash(values):
    """Apply the Atbash transformation."""

    values = validate_values(values)

    return [
        (MODULUS - 1 - value) % MODULUS
        for value in values
    ]


# ============================================================
# CAESAR
# ============================================================

def caesar(values, shift):
    """Apply a Caesar shift."""

    values = validate_values(values)

    return [
        (value + shift) % MODULUS
        for value in values
    ]


def caesar_encrypt(values, shift):
    return caesar(values, shift)


def caesar_decrypt(values, shift):
    return caesar(values, -shift)


# ============================================================
# AFFINE
# ============================================================

def affine_encrypt(values, multiplier, offset):
    """Apply affine encryption: (a*x + b) mod 29."""

    values = validate_values(values)

    if gcd(multiplier, MODULUS) != 1:
        raise ValueError(
            "Multiplier must be relatively prime to the modulus."
        )

    return [
        (multiplier * value + offset) % MODULUS
        for value in values
    ]


def affine_decrypt(values, multiplier, offset):
    """Reverse affine encryption."""

    values = validate_values(values)

    if gcd(multiplier, MODULUS) != 1:
        raise ValueError(
            "Multiplier must be relatively prime to the modulus."
        )

    inverse = pow(multiplier, -1, MODULUS)

    return [
        (inverse * (value - offset)) % MODULUS
        for value in values
    ]


# ============================================================
# VIGENERE
# ============================================================

def vigenere_encrypt(values, key, interrupter=False):
    """
    Vigenere encryption.

    Experimental interrupter mode:
    A zero-valued input does not advance the key.
    """

    values = validate_values(values)
    key = validate_key(key)

    encrypted = []
    key_position = 0

    for value in values:

        key_value = key[key_position % len(key)]

        encrypted.append(
            (value + key_value) % MODULUS
        )

        if not (interrupter and value == 0):
            key_position += 1

    return encrypted


def vigenere_decrypt(values, key, interrupter=False):
    """
    Vigenere decryption.

    In interrupter mode, a zero-valued ciphertext
    does not advance the key.

    This behavior is experimental and must be tested
    against the exact proposed cipher convention.
    """

    values = validate_values(values)
    key = validate_key(key)

    decrypted = []
    key_position = 0

    for value in values:

        key_value = key[key_position % len(key)]

        plaintext_value = (
            value - key_value
        ) % MODULUS

        decrypted.append(plaintext_value)

        if not (interrupter and value == 0):
            key_position += 1

    return decrypted


# ============================================================
# TOKEN KEYS
# ============================================================

def key_from_tokens(tokens):
    """Convert Gematria Primus tokens into numeric key values."""

    key = []

    for token in tokens:
        normalized = token.upper()

        if normalized not in TOKEN_TO_VALUE:
            raise ValueError(f"Unknown alphabet token: {token}")

        key.append(TOKEN_TO_VALUE[normalized])

    return validate_key(key)


# ============================================================
# FIBONACCI STREAM
# ============================================================

def fibonacci_stream(length, seed=(3, 5)):
    """
    Generate a Fibonacci-like sequence modulo 29.

    Recurrence:
        next = (previous + current) mod 29
    """

    if not isinstance(length, int) or length < 0:
        raise ValueError("Length must be a nonnegative integer.")

    if (
        not isinstance(seed, (list, tuple))
        or len(seed) != 2
    ):
        raise ValueError("Seed must contain exactly two integers.")

    first, second = seed

    if not isinstance(first, int) or not isinstance(second, int):
        raise TypeError("Seed values must be integers.")

    first %= MODULUS
    second %= MODULUS

    if length == 0:
        return []

    if length == 1:
        return [first]

    stream = [first, second]

    while len(stream) < length:
        next_value = (
            stream[-1] + stream[-2]
        ) % MODULUS

        stream.append(next_value)

    return stream[:length]


# ============================================================
# FIBONACCI ENCRYPTION
# ============================================================

def fibonacci_encrypt(
    values,
    seed=(3, 5),
    calendar_offset=0,
):
    """
    Experimental Fibonacci-stream encryption.

    calendar_offset determines the starting position
    in the generated stream.
    """

    values = validate_values(values)
    calendar_offset = validate_offset(calendar_offset)

    stream = fibonacci_stream(
        len(values) + calendar_offset,
        seed=seed,
    )

    stream = stream[calendar_offset:]

    return [
        (value + stream[index]) % MODULUS
        for index, value in enumerate(values)
    ]


# ============================================================
# FIBONACCI DECRYPTION
# ============================================================

def fibonacci_decrypt(
    values,
    seed=(3, 5),
    calendar_offset=0,
):
    """
    Experimental Fibonacci-stream decryption.

    Uses the same seed and calendar offset as encryption.
    """

    values = validate_values(values)
    calendar_offset = validate_offset(calendar_offset)

    stream = fibonacci_stream(
        len(values) + calendar_offset,
        seed=seed,
    )

    stream = stream[calendar_offset:]

    return [
        (value - stream[index]) % MODULUS
        for index, value in enumerate(values)
    ]


# ============================================================
# RENDERING
# ============================================================

def render(values):
    """Convert numeric values back into GP tokens."""

    values = validate_values(values)

    return "".join(decode_values(values))


def render_separated(values):
    """Render GP tokens separated by spaces."""

    values = validate_values(values)

    return " ".join(decode_values(values))


# ============================================================
# BUILT-IN VALIDATION
# ============================================================

def run_validation():

    print("=" * 55)
    print("ENOCH-29 CIPHER ENGINE")
    print("INTERNAL VALIDATION")
    print("=" * 55)

    original = [0, 1, 5, 10, 20, 28]

    # Atbash
    assert atbash(atbash(original)) == original
    print("PASS: Atbash")

    # Caesar
    encrypted = caesar_encrypt(original, 7)
    recovered = caesar_decrypt(encrypted, 7)
    assert recovered == original
    print("PASS: Caesar")

    # Affine
    encrypted = affine_encrypt(original, 3, 4)
    recovered = affine_decrypt(encrypted, 3, 4)
    assert recovered == original
    print("PASS: Affine")

    # Vigenere
    key = [3, 5, 8]
    encrypted = vigenere_encrypt(original, key)
    recovered = vigenere_decrypt(encrypted, key)
    assert recovered == original
    print("PASS: Vigenere")

    # Fibonacci
    encrypted = fibonacci_encrypt(original)
    recovered = fibonacci_decrypt(encrypted)
    assert recovered == original
    print("PASS: Fibonacci")

    # Fibonacci offset
    encrypted = fibonacci_encrypt(
        original,
        calendar_offset=16,
    )

    recovered = fibonacci_decrypt(
        encrypted,
        calendar_offset=16,
    )

    assert recovered == original
    print("PASS: Fibonacci calendar offset")

    # Token rendering
    assert render([0, 1, 2]) == "FUTH"
    print("PASS: Token rendering")

    print("\nAll internal validation tests passed.")


if __name__ == "__main__":
    run_validation()
