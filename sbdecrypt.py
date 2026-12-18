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
    parser = argparse.ArgumentParser(description='Block Cipher with CBC Decryption')
    parser.add_argument('password', type=str, help='Password for decryption')
    parser.add_argument('ciphertext', type=str, help='Input ciphertext file')
    parser.add_argument('plaintext', type=str, help='Output plaintext file')
    args = parser.parse_args()

    password = args.password
    ciphertext = args.ciphertext
    plaintext = args.plaintext

    seed = hash(password)
    VI = keyblock(seed)

    file2 = open(plaintext, "wb" )
    with open(ciphertext, "rb") as file:

        filesize = Path(ciphertext).stat().st_size
        numBlocks = filesize / 16
        Xnblock = keyblock(VI[15])
        blockcipher = VI
        newblock = [0] * 16
        finaltext = [0] * 16

        i = 0
        while (i < numBlocks):

            if(i == numBlocks-1):
                block = file.read(16)

                for j in range (0,16):
                    newblock[j] = block[j] ^ Xnblock[j]

                for a in range (15,-1,-1):
                    first = Xnblock[a] & 0xf
                    second = (Xnblock[a] >> 4) & 0xf
                    newblock[first], newblock[second] = newblock[second], newblock[first]

                for j in range (0,16):
                    finaltext[j] = blockcipher[j] ^ newblock[j]
                blockcipher = finaltext[:]

                padsize = finaltext[15]
                finaltext = finaltext[: len(finaltext) - padsize]

                for k in range (0,(16-padsize)):
                    file2.write(bytes([finaltext[k]]))
                i = i+1

            else:
                block = file.read(16)

                for j in range (0,16):
                    newblock[j] = block[j] ^ Xnblock[j]

                for a in range (15,-1,-1):
                    first = Xnblock[a] & 0xf
                    second = (Xnblock[a] >> 4) & 0xf
                    newblock[first], newblock[second] = newblock[second], newblock[first]


                for k in range (0,16):
                    finaltext[k] = blockcipher[k] ^ newblock[k]

                blockcipher = block[:]

                for b in range(0,16):
                    file2.write(bytes([finaltext[b]]))

                Xnnblock = keyblock(Xnblock[15])
                Xnblock = Xnnblock[:]

                i = i+1

    file.close()
    file2.close()

if __name__ == '__main__':
    main()
