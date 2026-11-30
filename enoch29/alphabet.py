
"""
ENOCH-29
Gematria Primus Alphabet Module
"""

GP_ALPHABET = (
    "F", "U", "TH", "O", "R", "C", "G", "W", "H", "N",
    "I", "J", "EO", "P", "X", "S", "T", "B", "E", "M",
    "L", "NG", "D", "OE", "A", "AE", "Y", "IA", "EA"
)

MODULUS = len(GP_ALPHABET)

TOKEN_TO_VALUE = {
    token: index
    for index, token in enumerate(GP_ALPHABET)
}


def encode_tokens(tokens):
    """Convert Gematria Primus tokens into numerical values."""

    result = []

    for token in tokens:
        token = str(token).strip().upper()

        if token not in TOKEN_TO_VALUE:
            raise ValueError(f"Unknown token: {token}")

        result.append(TOKEN_TO_VALUE[token])

    return result


def decode_values(values):
    """Convert numerical values back into GP tokens."""

    result = []

    for value in values:
        if not isinstance(value, int) or not 0 <= value < MODULUS:
            raise ValueError(f"Invalid value: {value}")

        result.append(GP_ALPHABET[value])

    return result
