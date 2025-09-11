#!/usr/bin/python3

import os
import sys
from pathlib import Path
import sys
from sys import argv

keyfile = str(argv[1])
ciphertext = str(argv[2])
plaintext = str(argv[3])

file1 = open(keyfile , "rb", buffering=0)
key = file1.readall()
keySize = Path(keyfile).stat().st_size

file2 = open(plaintext, "wb" )

with open(ciphertext, "rb") as file:
    i = 0
    while True :
        byte = file.read(1)
        if not byte:
            break
        e = (byte[0] - key[i % keySize] + 256) % 256
        file2.write(bytes([e]))
        i = i+1

file.close()
file1.close()
file2.close()
