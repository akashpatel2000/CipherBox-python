#!/usr/bin/python3

import sys
from sys import argv
from pathlib import Path
import os

def hash(password):
    i = 0
    hash = 0
    while(i != len(password)):
        hash = (ord(password[i]) + (hash << 6) + (hash << 16) - hash)
        i = i+1
    return hash

def linear(value):
    a = 1103515245
    c = 12345
    m = 256
    value1 = (a * value + c) % m
    return value1


import argparse

def main():
    parser = argparse.ArgumentParser(description='Stream Cipher Encryption')
    parser.add_argument('password', type=str, help='Password for encryption')
    parser.add_argument('plaintext', type=str, help='Input plaintext file')
    parser.add_argument('ciphertext', type=str, help='Output ciphertext file')
    args = parser.parse_args()

    password = args.password
    plaintext = args.plaintext
    ciphertext = args.ciphertext

    seed = hash(password)

    file2 = open(ciphertext, "wb" )

    with open(plaintext, "rb") as file:
        i = 0
        Xn = seed
        while True :
            byte = file.read(1)
            if not byte:
                break
            Xnn = linear(Xn)
            e = (byte[0] ^ Xnn)
            file2.write(bytes([e]))
            Xn = Xnn
            i = i+1

    file.close()
    file2.close()

if __name__ == '__main__':
    main()
