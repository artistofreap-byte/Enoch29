# Cicada 3301 comparison protocol

This is a protocol, not a claim of a discovered connection.

1. Select one specific, primary-source Cicada artifact and record its URL, retrieval date, exact byte-for-byte contents, and SHA-256 hash.
2. State the proposed mapping from artifact elements to the 29-symbol alphabet, Fibonacci stream, calendar days, or gates before running the test.
3. Define a measurable expected result (for example, a specific plaintext, checksum, or structural property) and a clear failure condition.
4. Compare against randomized controls and alternative parameter choices to estimate how often similar matches occur by chance.
5. Preserve all negative results and parameter sweeps. Do not report only the best-looking output.
6. A substring match, numerical coincidence, or resemblance to a calendar boundary is not a verified decryption.

The existing cipher engine README already documents the artificial test key, unverified ciphertext provenance, ambiguous greedy token parsing, and weak lexical scoring. Those warnings remain in force.
