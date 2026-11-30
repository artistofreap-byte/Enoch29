# Experimental Gematria Primus-Inspired Cryptanalysis

**Status:** experimental research code — not a verified Cicada 3301 solver.

This repository contains a Python implementation of a Gematria Primus-inspired token-processing experiment. It preserves the original project's main ideas:

- a 29-token alphabet;
- greedy token parsing for multi-character token labels;
- a Fibonacci-like sequence modulo 29, starting with seeds `3` and `5`;
- optional five-column transposition;
- two experimental dynamic key-indexing modes;
- a repeating-key baseline;
- a simple target-word scan and text report.

## Important limitations

1. **The key is a test key.** `TEST_KEY = list(range(29))` is deliberately artificial. It exists so the program can run end-to-end. It is not claimed to be the Cicada 3301 key.
2. **The ciphertext's provenance is unverified here.** The sample is carried over from the supplied script. This project does not assert that it is an authentic Cicada 3301 ciphertext.
3. **Token boundaries may be ambiguous.** Tokens such as `TH`, `EO`, `NG`, `OE`, `AE`, and `IA` contain two letters. If token names are concatenated without separators, more than one tokenization may be possible. The parser uses a greedy two-character match; it does not solve that ambiguity.
4. **Word matches are not proof.** Finding common strings such as `THE` or `WEB` can happen by chance, especially in long outputs. A real decryption claim requires independent validation and a documented cipher/key hypothesis.
5. **The cipher design is experimental.** The Fibonacci seeds, five-column transposition, and key progression are choices made by this implementation. The code does not establish that Cicada 3301 used them.

## Requirements

- Python 3.10 or newer
- No third-party packages required

## Run it

Run the built-in tests:

```bash
python cicada_gp_engine.py --test
```

Run the analysis and write a report to `master_report.txt` in the current directory:

```bash
python cicada_gp_engine.py
```

Choose a different transposition width or report path:

```bash
python cicada_gp_engine.py --columns 5 --report reports/master_report.txt
```

## Main components

| Component | Purpose |
|---|---|
| `GP_ALPHABET` | Ordered list of 29 token labels |
| `generate_fibonacci_stream()` | Builds a Fibonacci-like sequence modulo 29 |
| `parse_input_indices()` | Converts token labels to numeric indices |
| `transpose_indices()` | Reads a complete rectangular grid column by column |
| `decrypt_candidates()` | Runs the two dynamic modes and baseline |
| `run_master_engine()` | Prints and optionally saves the report |
| `run_self_tests()` | Runs deterministic checks on utility functions |

## Reproducibility and next research steps

Before treating any output as a plaintext candidate:

1. Cite the exact primary source for the ciphertext and preserve its original formatting.
2. Establish whether the input is rune glyphs, numeric values, or concatenated token names.
3. Document the cipher/key hypothesis and why the chosen parameters are justified.
4. Test the implementation against a small known plaintext/ciphertext pair.
5. Compare candidates using more than a handful of common substrings; ideally use a language-scoring method and independent cryptographic checks.
6. Record parameters, input hash, code version, and output so another researcher can reproduce the result.

## Project disclaimer

This is a learning and research tool. It does not claim to solve Cicada 3301, recover a confirmed hidden message, or reproduce an established Cicada 3301 method.
