"""ENOCH-29 experimental modular cipher.

This is a reversible research construction, not a verified Cicada 3301 cipher
and not suitable for protecting real secrets.

Encryption:
    C[i] = (P[i] + K[i mod key_length] - F[i] + O) mod 29

where F is a Fibonacci-like stream modulo 29, seeded by (3, 5), and O is
364 mod 29 (= 16) when the experimental calendar offset is enabled.
"""

from .alphabet import MODULUS

ENOCH_YEAR_DAYS = 364
CALENDAR_OFFSET = ENOCH_YEAR_DAYS % MODULUS
DEFAULT_SEED = (3, 5)


def _validate_values(values, label, allow_empty=False):
    values = list(values)
    if not values and not allow_empty:
        raise ValueError(f"{label} cannot be empty.")
    for index, value in enumerate(values):
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError(f"{label}[{index}] must be an integer.")
        if not 0 <= value < MODULUS:
            raise ValueError(f"{label}[{index}] must be between 0 and 28.")
    return values


def fibonacci_stream(length, seed=DEFAULT_SEED):
    """Return `length` Fibonacci-like values modulo 29."""
    if isinstance(length, bool) or not isinstance(length, int):
        raise TypeError("length must be an integer.")
    if length < 0:
        raise ValueError("length cannot be negative.")
    if len(seed) != 2:
        raise ValueError("seed must contain exactly two integers.")

    a, b = seed
    if any(isinstance(x, bool) or not isinstance(x, int) for x in seed):
        raise TypeError("Fibonacci seed values must be integers.")

    a %= MODULUS
    b %= MODULUS
    stream = []
    for _ in range(length):
        stream.append(a)
        a, b = b, (a + b) % MODULUS
    return stream


def encrypt(values, key, *, seed=DEFAULT_SEED, use_calendar_offset=True):
    """Encrypt GP values. Returns a list of integers in the range 0..28."""
    plaintext = _validate_values(values, "plaintext", allow_empty=True)
    key_values = _validate_values(key, "key")
    fib = fibonacci_stream(len(plaintext), seed)
    offset = CALENDAR_OFFSET if use_calendar_offset else 0

    return [
        (value + key_values[i % len(key_values)] - fib[i] + offset) % MODULUS
        for i, value in enumerate(plaintext)
    ]


def decrypt(values, key, *, seed=DEFAULT_SEED, use_calendar_offset=True):
    """Decrypt values previously produced by `encrypt` with matching settings."""
    ciphertext = _validate_values(values, "ciphertext", allow_empty=True)
    key_values = _validate_values(key, "key")
    fib = fibonacci_stream(len(ciphertext), seed)
    offset = CALENDAR_OFFSET if use_calendar_offset else 0

    return [
        (value - key_values[i % len(key_values)] + fib[i] - offset) % MODULUS
        for i, value in enumerate(ciphertext)
    ]


def describe_parameters(*, seed=DEFAULT_SEED, use_calendar_offset=True):
    """Return a small, printable description of the experimental parameters."""
    return {
        "modulus": MODULUS,
        "fibonacci_seed": tuple(seed),
        "enoch_year_days": ENOCH_YEAR_DAYS,
        "calendar_offset": CALENDAR_OFFSET if use_calendar_offset else 0,
        "calendar_offset_enabled": bool(use_calendar_offset),
    }
