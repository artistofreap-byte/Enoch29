
"""
ENOCH-29 Gematria Primus Alphabet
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


def decode_values(values):
    return [GP_ALPHABET[value] for value in values]


def encode_tokens(tokens):
    return [TOKEN_TO_VALUE[token.upper()] for token in tokens]
