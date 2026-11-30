"""Gematria Primus token definitions used by the ENOCH-29 experiments.

Tokens must be supplied explicitly (for example, "F U TH O R").
Compact concatenated text is intentionally not guessed because multi-letter
tokens such as TH, EO, NG, OE, AE, IA, and EA make parsing ambiguous.
"""

GP_ALPHABET = (
    "F", "U", "TH", "O", "R", "C", "G", "W", "H", "N",
    "I", "J", "EO", "P", "X", "S", "T", "B", "E", "M",
    "L", "NG", "D", "OE", "A", "AE", "Y", "IA", "EA",
)

MODULUS = len(GP_ALPHABET)
TOKEN_TO_VALUE = {token: index for index, token in enumerate(GP_ALPHABET)}


def encode_tokens(tokens):
    """Convert an iterable of explicit GP tokens into values 0..28."""
    result = []
    for token in tokens:
        normalized = str(token).strip().upper()
        if normalized not in TOKEN_TO_VALUE:
            raise ValueError(f"Unknown Gematria Primus token: {token!r}")
        result.append(TOKEN_TO_VALUE[normalized])
    return result


def decode_values(values):
    """Convert values 0..28 back into explicit GP tokens."""
    result = []
    for value in values:
        if not isinstance(value, int) or not 0 <= value < MODULUS:
            raise ValueError(f"GP values must be integers from 0 to 28; got {value!r}")
        result.append(GP_ALPHABET[value])
    return result
