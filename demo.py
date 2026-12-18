#!/usr/bin/env python3

import subprocess
import sys
import os
import tempfile

def run_cmd(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error running command: {cmd}")
        print(result.stderr)
        sys.exit(1)
    return result

def main():
    # Test files
    plaintext_file = "TestFiles/plaintext.txt"
    key_file = "TestFiles/key.txt"
    
    # Create temporary directory for output files
    with tempfile.TemporaryDirectory() as tmpdir:
        vencrypt_out = os.path.join(tmpdir, "vencrypt_out.bin")
        vdecrypt_out = os.path.join(tmpdir, "vdecrypt_out.bin")
        scrypt_out = os.path.join(tmpdir, "scrypt_out.bin")
        scrypt_decrypt_out = os.path.join(tmpdir, "scrypt_decrypt_out.bin")
        sbencrypt_out = os.path.join(tmpdir, "sbencrypt_out.bin")
        sbdecrypt_out = os.path.join(tmpdir, "sbdecrypt_out.bin")
        
        # Run vigenere cipher
        print("=== Vigenère Cipher ===")
        run_cmd(f"python vencrypt.py {key_file} {plaintext_file} {vencrypt_out}")
        run_cmd(f"python vdecrypt.py {key_file} {vencrypt_out} {vdecrypt_out}")
        
        # Read and display results
        with open(vencrypt_out, "rb") as f:
            ciphertext_hex = f.read().hex()
            print(f"Ciphertext (hex): {ciphertext_hex}")
        
        with open(vdecrypt_out, "rb") as f:
            decrypted_text = f.read().decode('utf-8')
            print(f"Decrypted text: {decrypted_text}")
        
        # Run stream cipher
        print("\n=== Stream Cipher ===")
        run_cmd(f"python scrypt.py mypassword {plaintext_file} {scrypt_out}")
        run_cmd(f"python scrypt.py mypassword {scrypt_out} {scrypt_decrypt_out}")
        
        with open(scrypt_out, "rb") as f:
            ciphertext_hex = f.read().hex()
            print(f"Ciphertext (hex): {ciphertext_hex}")
        
        # Run block cipher
        print("\n=== Block Cipher ===")
        run_cmd(f"python sbencrypt.py mypassword {plaintext_file} {sbencrypt_out}")
        run_cmd(f"python sbdecrypt.py mypassword {sbencrypt_out} {sbdecrypt_out}")
        
        with open(sbencrypt_out, "rb") as f:
            ciphertext_hex = f.read().hex()
            print(f"Ciphertext (hex): {ciphertext_hex}")
        
        with open(sbdecrypt_out, "rb") as f:
            decrypted_text = f.read().decode('utf-8')
            print(f"Decrypted text: {decrypted_text}")

if __name__ == '__main__':
    main()
