# CipherBox-python

This project implements teaching ciphers in Python 3. These ciphers are for educational purposes and are not secure for production use. No external packages are required.

## Features

- **Binary Vigenère Cipher**: Byte-level substitution using a repeating key.
- **Stream Cipher**: Uses a linear congruential generator (LCG) and sdbm hash for XOR-based encryption.
- **Block Cipher**: Implements 16-byte block processing with Cipher Block Chaining (CBC), PKCS-style padding, and byte shuffling.

## Usage

### Vigenère Cipher
```bash
python vencrypt.py keyfile message.bin ciphertext.bin
python vdecrypt.py keyfile ciphertext.bin message.bin
```

### Stream Cipher
```bash
python scrypt.py mypassword message.bin ciphertext.bin   # run again on the ciphertext to decrypt
```

### Block Cipher
```bash
python sbencrypt.py mypassword message.bin ciphertext.bin
python sbdecrypt.py mypassword ciphertext.bin message.bin
```

### Demonstration
```bash
python demo.py
```

### Testing
```bash
python -m unittest discover -s tests
```

## Screenshots
![Demo](docs/demo.png)

## File Overview
- `vencrypt.py` / `vdecrypt.py`: Vigenère Cipher
- `scrypt.py`: Stream Cipher
- `sbencrypt.py` / `sbdecrypt.py`: Block Cipher
- `demo.py`: Demonstration script
- `tests/`: Unit tests
