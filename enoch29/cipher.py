
"""
ENOCH-29
Experimental Encryption and Decryption Engine
"""

from .alphabet import MODULUS

ENOCH_YEAR_DAYS = 364
CALENDAR_OFFSET = ENOCH_YEAR_DAYS % MODULUS

DEFAULT_SEED = (3, 5)


def fibonacci_stream(length, seed=DEFAULT_SEED):
    """Generate Fibonacci values modulo 29."""

    if length < 0:
        raise ValueError("Length cannot be negative.")

    a, b = seed
    stream = []

    for _ in range(length):
        stream.append(a % MODULUS)
        a, b = b, (a + b) % MODULUS

    return stream


def validate_values(values, name):
    """Validate numerical alphabet values."""

    values = list(values)

    for value in values:
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError(f"{name} must contain integers.")

        if not 0 <= value < MODULUS:
            raise ValueError(f"{name} values must be 0 through 28.")

    return values


def encrypt(plaintext, key, use_calendar_offset=True):
    """Encrypt numerical Gematria Primus values."""

    plaintext = validate_values(plaintext, "Plaintext")
    key = validate_values(key, "Key")

    if not key:
        raise ValueError("Encryption key cannot be empty.")

    fib = fibonacci_stream(len(plaintext))

    offset = CALENDAR_OFFSET if use_calendar_offset else 0

    ciphertext = []

    for i, value in enumerate(plaintext):
        result = (
            value + key[i % len(key)] - fib[i] + offset
        ) % MODULUS

        ciphertext.append(result)

    return ciphertext


def decrypt(ciphertext, key, use_calendar_offset=True):
    """Decrypt ENOCH-29 numerical values."""

    ciphertext = validate_values(ciphertext, "Ciphertext")
    key = validate_values(key, "Key")

    if not key:
        raise ValueError("Decryption key cannot be empty.")

    fib = fibonacci_stream(len(ciphertext))

    offset = CALENDAR_OFFSET if use_calendar_offset else 0

    plaintext = []

    for i, value in enumerate(ciphertext):
        result = (
            value - key[i % len(key)] + fib[i] - offset
        ) % MODULUS

        plaintext.append(result)

    return plaintext
