#!/usr/bin/python3

import os
import sys
from pathlib import Path
import sys
from sys import argv

import argparse

def main():
    parser = argparse.ArgumentParser(description='Vigenère Cipher Encryption')
    parser.add_argument('keyfile', type=str, help='Key file for encryption')
    parser.add_argument('plaintext', type=str, help='Input plaintext file')
    parser.add_argument('ciphertext', type=str, help='Output ciphertext file')
    args = parser.parse_args()

    keyfile = args.keyfile
    plaintext = args.plaintext
    ciphertext = args.ciphertext

    file1 = open(keyfile , "rb", buffering=0)
    key = file1.read()
    keySize = Path(keyfile).stat().st_size

    file2 = open(ciphertext, "wb" )

    with open(plaintext, "rb") as file:
        i = 0
        while True :
            byte = file.read(1)
            if not byte:
                break
            e = (byte[0] + key[i % keySize]) % 256
            file2.write(bytes([e]))
            i = i+1

    file.close()
    file1.close()
    file2.close()

if __name__ == '__main__':
    main()
