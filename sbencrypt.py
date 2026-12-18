import sys
from sys import argv
from pathlib import Path
import os
import math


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

def keyblock(value):
    keyblock = [0] * 16
    Xn = value
    for i in range (0,16):
        keyblock[i] = linear(Xn)
        Xn = keyblock[i]
    return keyblock


import argparse

def main():
    parser = argparse.ArgumentParser(description='Block Cipher with CBC Encryption')
    parser.add_argument('password', type=str, help='Password for encryption')
    parser.add_argument('plaintext', type=str, help='Input plaintext file')
    parser.add_argument('ciphertext', type=str, help='Output ciphertext file')
    args = parser.parse_args()

    password = args.password
    plaintext = args.plaintext
    ciphertext = args.ciphertext

    seed = hash(password)
    VI = keyblock(seed)

    file2 = open(ciphertext, "wb" )
    with open(plaintext, "rb") as file:

        filesize = Path(plaintext).stat().st_size
        padsize = 16 - (filesize % 16)
        pad = bytes([padsize]) * padsize
        numBlocks = math.floor(filesize / 16) + 1
        Xnblock = keyblock(VI[15])
        blockcipher = VI
        newblockcipher = [0] * 16
        finalcipher = [0] * 16

        i = 0
        while (i < numBlocks):
            if(i == (numBlocks - 1)):
                block = file.read(16)
                block = block + pad

            else:
                block = file.read(16)

            for x in range (0,16):
                newblockcipher[x] = (block[x] ^ blockcipher[x])
            blockcipher = newblockcipher

            for a in range (0,16):
                first = Xnblock[a] & 0xf
                second = (Xnblock[a] >> 4) & 0xf
                blockcipher[first], blockcipher[second] = blockcipher[second], blockcipher[first]

            for j in range (0,16):
                finalcipher[j] = blockcipher[j] ^ Xnblock[j]
            blockcipher = finalcipher

            for k in range (0,16):
                file2.write(bytes([finalcipher[k]]))

            Xnnblock = keyblock(Xnblock[15])
            Xnblock = Xnnblock
            i = i+1

    file.close()
    file2.close()

if __name__ == '__main__':
    main()
