import unittest

from enoch29 import (
    CALENDAR_OFFSET,
    GP_ALPHABET,
    decode_values,
    decrypt,
    encode_tokens,
    encrypt,
    fibonacci_stream,
)


class Enoch29Tests(unittest.TestCase):
    def test_alphabet_has_29_tokens(self):
        self.assertEqual(len(GP_ALPHABET), 29)

    def test_explicit_token_round_trip(self):
        tokens = ["F", "U", "TH", "EO", "NG", "AE"]
        self.assertEqual(decode_values(encode_tokens(tokens)), tokens)

    def test_known_fibonacci_prefix(self):
        self.assertEqual(fibonacci_stream(5), [3, 5, 8, 13, 21])

    def test_calendar_offset_is_16(self):
        self.assertEqual(CALENDAR_OFFSET, 16)

    def test_encrypt_decrypt_round_trip_with_offset(self):
        plaintext = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 28]
        key = [3, 5, 7, 11, 13]
        self.assertEqual(decrypt(encrypt(plaintext, key), key), plaintext)

    def test_encrypt_decrypt_round_trip_without_offset(self):
        plaintext = [28, 27, 26, 12, 4, 0]
        key = [0, 1, 2]
        ciphertext = encrypt(plaintext, key, use_calendar_offset=False)
        self.assertEqual(
            decrypt(ciphertext, key, use_calendar_offset=False),
            plaintext,
        )

    def test_empty_message_is_allowed(self):
        self.assertEqual(encrypt([], [1, 2]), [])
        self.assertEqual(decrypt([], [1, 2]), [])

    def test_invalid_key_is_rejected(self):
        with self.assertRaises(ValueError):
            encrypt([1, 2, 3], [])

    def test_out_of_range_values_are_rejected(self):
        with self.assertRaises(ValueError):
            encrypt([29], [1])


if __name__ == "__main__":
    unittest.main()
