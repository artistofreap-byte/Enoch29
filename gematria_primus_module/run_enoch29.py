"""Run a small ENOCH-29 demonstration from the project root."""

from enoch29 import decode_values, decrypt, describe_parameters, encrypt

# Values are illustrative GP indices, not a recovered plaintext.
sample_plaintext = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
sample_key = [3, 5, 7, 11, 13]

ciphertext = encrypt(sample_plaintext, sample_key)
recovered = decrypt(ciphertext, sample_key)

print("ENOCH-29 experimental demonstration")
print("Parameters:", describe_parameters())
print("Plaintext values:", sample_plaintext)
print("Ciphertext values:", ciphertext)
print("Recovered values:", recovered)
print("Round-trip test:", recovered == sample_plaintext)
print("Recovered GP tokens:", decode_values(recovered))
