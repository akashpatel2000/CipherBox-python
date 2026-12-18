import unittest
import subprocess
import tempfile
import os
import sys

class TestRoundTrip(unittest.TestCase):
    
    def test_vigenere_roundtrip(self):
        # Create temporary files
        with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
            f.write("tobeornottobethatisthequestion")
            plaintext_file = f.name
        
        key_content = "hamlet"
        with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
            f.write(key_content)
            key_file = f.name
        
        with tempfile.NamedTemporaryFile(delete=False) as f:
            ciphertext_file = f.name
        
        with tempfile.NamedTemporaryFile(delete=False) as f:
            decrypted_file = f.name
        
        # Encrypt
        result = subprocess.run([sys.executable, 'vencrypt.py', key_file, plaintext_file, ciphertext_file], 
                               capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        
        # Decrypt
        result = subprocess.run([sys.executable, 'vdecrypt.py', key_file, ciphertext_file, decrypted_file], 
                               capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        
        # Check if decrypted matches original
        with open(plaintext_file, 'r') as f:
            original = f.read()
        
        with open(decrypted_file, 'r') as f:
            decrypted = f.read()
        
        self.assertEqual(original, decrypted)
        
        # Cleanup
        os.unlink(plaintext_file)
        os.unlink(key_file)
        os.unlink(ciphertext_file)
        os.unlink(decrypted_file)
    
    def test_stream_cipher_deterministic(self):
        # Create temporary files
        with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
            f.write("tobeornottobethatisthequestion")
            plaintext_file = f.name
        
        with tempfile.NamedTemporaryFile(delete=False) as f:
            ciphertext_file1 = f.name
        
        with tempfile.NamedTemporaryFile(delete=False) as f:
            ciphertext_file2 = f.name
        
        # Encrypt twice with same password
        result1 = subprocess.run([sys.executable, 'scrypt.py', 'mypassword', plaintext_file, ciphertext_file1], 
                                capture_output=True, text=True)
        self.assertEqual(result1.returncode, 0)
        
        result2 = subprocess.run([sys.executable, 'scrypt.py', 'mypassword', plaintext_file, ciphertext_file2], 
                                capture_output=True, text=True)
        self.assertEqual(result2.returncode, 0)
        
        # Check if both ciphertexts are identical
        with open(ciphertext_file1, 'rb') as f:
            ct1 = f.read()
        
        with open(ciphertext_file2, 'rb') as f:
            ct2 = f.read()
        
        self.assertEqual(ct1, ct2)
        
        # Cleanup
        os.unlink(plaintext_file)
        os.unlink(ciphertext_file1)
        os.unlink(ciphertext_file2)
    
    def test_block_cipher_roundtrip(self):
        # Create temporary files
        with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
            f.write("tobeornottobethatisthequestion")
            plaintext_file = f.name
        
        with tempfile.NamedTemporaryFile(delete=False) as f:
            ciphertext_file = f.name
        
        with tempfile.NamedTemporaryFile(delete=False) as f:
            decrypted_file = f.name
        
        # Encrypt
        result = subprocess.run([sys.executable, 'sbencrypt.py', 'mypassword', plaintext_file, ciphertext_file], 
                               capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        
        # Decrypt
        result = subprocess.run([sys.executable, 'sbdecrypt.py', 'mypassword', ciphertext_file, decrypted_file], 
                               capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        
        # Check if decrypted matches original
        with open(plaintext_file, 'r') as f:
            original = f.read()
        
        with open(decrypted_file, 'r') as f:
            decrypted = f.read()
        
        self.assertEqual(original, decrypted)
        
        # Cleanup
        os.unlink(plaintext_file)
        os.unlink(ciphertext_file)
        os.unlink(decrypted_file)

if __name__ == '__main__':
    unittest.main()
