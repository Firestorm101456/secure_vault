import json
import tempfile
import unittest
from pathlib import Path

from cryptography.exceptions import InvalidTag

import secure_vault as vault


class SecureVaultTests(unittest.TestCase):
    def test_round_trip(self):
        package = vault.encrypt_bytes(b"hello", "pw")
        self.assertEqual(vault.decrypt_bytes(package, "pw"), b"hello")

    def test_wrong_password(self):
        package = vault.encrypt_bytes(b"hello", "pw")
        with self.assertRaises(InvalidTag):
            vault.decrypt_bytes(package, "wrong")

    def test_wrong_filename(self):
        package = vault.encrypt_bytes(b"hello", "pw", associated_data=b"a.txt")
        with self.assertRaises(InvalidTag):
            vault.decrypt_bytes(package, "pw", associated_data=b"b.txt")

    def test_malformed_packages(self):
        good = json.loads(vault.encrypt_bytes(b"hello", "pw"))
        for bad in (5, [], {**good, "salt": 5}, {**good, "ciphertext": None}):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                vault.decrypt_bytes(json.dumps(bad).encode(), "pw")

    def test_same_file_detected(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "a.txt"
            path.write_text("x")
            self.assertTrue(vault.is_same_file(path, path))
            self.assertFalse(vault.is_same_file(path, Path(folder) / "b.txt"))


if __name__ == "__main__":
    unittest.main()
