# ENOCH-29 — Experimental Cryptanalysis Research Module

ENOCH-29 is a standalone Python research module exploring a reversible
modular transformation over the 29-token Gematria Primus alphabet.

It combines:
- the 29-symbol Gematria Primus token ordering from the existing research code;
- a Fibonacci-like stream modulo 29, seeded by `(3, 5)`;
- an optional calendar offset derived from `364 mod 29 = 16`.

## Research status

This is an experimental construction. It is **not** a verified Cicada 3301
cipher, does not establish a historical connection between the Book of Enoch
and Cicada 3301, and is not suitable for real-world security.

The 364-day value is used as a hypothesis-driven numerical parameter. Its use
here does not prove that the original text or Cicada puzzles employ this offset.

## Project layout

```text
enoch29/
  __init__.py
  alphabet.py
  cipher.py
tests/
  test_cipher.py
run_enoch29.py
```

## Requirements

Python 3.10 or newer. No third-party packages are required.

## Run the demonstration

From the project root:

```bash
python run_enoch29.py
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## API example

```python
from enoch29 import encrypt, decrypt, encode_tokens, decode_values

message = encode_tokens(["F", "U", "TH", "O", "R"])
key = [3, 5, 7, 11, 13]

ciphertext = encrypt(message, key)
recovered = decrypt(ciphertext, key)

assert recovered == message
print(decode_values(recovered))
```

Tokens must be supplied explicitly. For example, `"TH"` is one alphabet
token, so compact strings such as `"FUTH"` are ambiguous without a defined
segmentation rule. This module intentionally avoids silently guessing.

## Cipher definition

Let `P[i]` be a plaintext value, `K` the repeating numerical key, `F[i]` the
Fibonacci-like stream, and `O` the optional offset:

```text
C[i] = (P[i] + K[i mod len(K)] - F[i] + O) mod 29
```

The inverse is:

```text
P[i] = (C[i] - K[i mod len(K)] + F[i] - O) mod 29
```

When enabled, `O = 364 mod 29 = 16`. Disable it with
`use_calendar_offset=False` to run a baseline comparison.

## Reproducibility notes

- Encryption and decryption must use the same key, seed, and offset setting.
- Values are integers from 0 through 28.
- The key is an experimental input, not a recovered Cicada key.
- A successful round trip proves implementation consistency only; it does
  not prove that a candidate plaintext is historically or cryptographically
  correct.
