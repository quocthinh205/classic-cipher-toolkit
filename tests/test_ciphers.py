"""Unit tests for Classic Cipher Toolkit."""

import unittest

from ciphers import atbash, caesar, rail_fence, vigenere, xor_cipher


class TestCaesarCipher(unittest.TestCase):
    def test_encrypt_decrypt_roundtrip(self) -> None:
        plaintext = "Hello, World! 2026"
        ciphertext = caesar.encrypt(plaintext, 3)
        self.assertEqual(ciphertext, "Khoor, Zruog! 2026")
        self.assertEqual(caesar.decrypt(ciphertext, 3), plaintext)

    def test_negative_and_large_shift(self) -> None:
        self.assertEqual(caesar.encrypt("ABC xyz", 29), "DEF abc")
        self.assertEqual(caesar.decrypt("DEF abc", -23), "ABC xyz")

    def test_auto_brute_force(self) -> None:
        plaintext = "Attack at dawn! The secret message is ready."
        ciphertext = caesar.encrypt(plaintext, 17)
        best = caesar.auto_crack(ciphertext)
        self.assertEqual(best["shift"], 17)
        self.assertEqual(best["plaintext"], plaintext)

        all_results = caesar.brute_force(ciphertext)
        self.assertEqual(len(all_results), 25)
        self.assertEqual(all_results[0]["shift"], 17)


class TestVigenereCipher(unittest.TestCase):
    def test_encrypt_decrypt_roundtrip(self) -> None:
        plaintext = "Attack at Dawn! 123"
        key = "LEMON"
        ciphertext = vigenere.encrypt(plaintext, key)
        self.assertEqual(ciphertext, "Lxfopv ef Rnhr! 123")
        self.assertEqual(vigenere.decrypt(ciphertext, key), plaintext)

    def test_invalid_key_raises(self) -> None:
        with self.assertRaises(ValueError):
            vigenere.encrypt("Hello", "12345!")


class TestAtbashCipher(unittest.TestCase):
    def test_symmetry_and_case(self) -> None:
        plaintext = "AbC xYz 123!"
        ciphertext = atbash.encrypt(plaintext)
        self.assertEqual(ciphertext, "ZyX cBa 123!")
        self.assertEqual(atbash.decrypt(ciphertext), plaintext)


class TestXorCipher(unittest.TestCase):
    def test_hex_roundtrip_unicode(self) -> None:
        plaintext = "Xin chào Việt Nam! Secret #1"
        key = "my_secret_key"
        encoded = xor_cipher.encrypt(plaintext, key, output_format="hex")
        self.assertEqual(xor_cipher.decrypt(encoded, key, input_format="hex"), plaintext)

    def test_base64_roundtrip(self) -> None:
        plaintext = "Classic Cipher Toolkit"
        key = "k3y!"
        encoded = xor_cipher.encrypt(plaintext, key, output_format="base64")
        self.assertEqual(xor_cipher.decrypt(encoded, key, input_format="base64"), plaintext)

    def test_empty_key_raises(self) -> None:
        with self.assertRaises(ValueError):
            xor_cipher.encrypt("hello", "")


class TestRailFenceCipher(unittest.TestCase):
    def test_encrypt_decrypt_three_rails(self) -> None:
        plaintext = "WEAREDISCOVEREDFLEEATONCE"
        ciphertext = rail_fence.encrypt(plaintext, 3)
        self.assertEqual(ciphertext, "WECRLTEERDSOEEFEAOCAIVDEN")
        self.assertEqual(rail_fence.decrypt(ciphertext, 3), plaintext)

    def test_various_rail_counts(self) -> None:
        plaintext = "Hello World! Classical Cryptography 2026"
        for rails in (2, 3, 4, 5, 7, 50):
            encrypted = rail_fence.encrypt(plaintext, rails)
            self.assertEqual(rail_fence.decrypt(encrypted, rails), plaintext)

    def test_invalid_rails_raises(self) -> None:
        with self.assertRaises(ValueError):
            rail_fence.encrypt("HELLO", 1)


if __name__ == "__main__":
    unittest.main()
