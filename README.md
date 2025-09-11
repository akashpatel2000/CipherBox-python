The python programs can be used to encrypt and decrypt any type of data before storing to the database.

This assignment implements three types of ciphers in Python:

1. **Binary Vigenère Cipher**

   * Encrypts/decrypts arbitrary binary files using a repeating key.
   * Works on byte-level substitution (0–255).


2. **Stream Cipher**

   * Uses a **linear congruential generator (LCG)** to produce a pseudorandom keystream.
   * Seed derived from a password using the **sdbm hash**.
   * Encryption/decryption is done via XOR of plaintext with keystream.


3. **Block Cipher with CBC & Byte Shuffling**

   * Processes data in **16-byte blocks**.
   * Adds **padding** to handle incomplete blocks.
   * Applies **Cipher Block Chaining (CBC)** for diffusion.
   * Shuffles bytes within blocks based on the keystream for confusion.


---

## Implementation Details

* **Binary Vigenère Cipher**

  * Encrypts each plaintext byte with the corresponding key byte:

    ```python
    ciphertext_byte = (plaintext_byte + key_byte) % 256
    ```
  * Key repeats if shorter than the plaintext.

* **Stream Cipher**

  * Keystream generator:

    ```
    X_{n+1} = (a * X_n + c) % 256
    ```

    where `a = 1103515245`, `c = 12345`, `m = 256`.
  * Password is hashed using **sdbm** to produce the initial seed.

* **Block Cipher with CBC**

  * 16-byte blocks processed sequentially.
  * Each block XORed with previous ciphertext (or IV for first block).
  * Bytes swapped within block based on keystream.
  * Padding added to last block using **PKCS-style padding**.

---

## Testing/Usage Instructions

1. **Binary Vigenère Cipher**

   ```bash
   python vencrypt.py keyfile message.bin ciphertext.bin
   python vdecrypt.py keyfile ciphertext.bin decrypted_message.bin
   diff message.bin decrypted_message.bin  # should produce no output
   ```

2. **Stream Cipher**

   ```bash
   python scrypt.py mypassword message.bin ciphertext.bin
   python scrypt.py mypassword ciphertext.bin decrypted_message.bin
   diff message.bin decrypted_message.bin
   ```

3. **Block Cipher**

   ```bash
   python sbencrypt.py mypassword message.bin ciphertext.bin
   python sbdecrypt.py mypassword ciphertext.bin decrypted_message.bin
   diff message.bin decrypted_message.bin
   ```


---

## Notes

* Programs are compatible across platforms.
* Python 3.6+ recommended.
* This project demonstrates **polyalphabetic substitution, stream ciphering, block ciphering, CBC, and padding**.

---
