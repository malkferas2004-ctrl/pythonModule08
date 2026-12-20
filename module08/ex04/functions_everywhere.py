#!/usr/bin/env python3
import sys

def shrink(x):
    print(x[:8])

def enlarge(x):
    print(x + "Z" * (8 - len(x)))

if len(sys.argv) == 1:
    print("none")
else:
    for x in sys.argv[1:]:
        if len(x) > 8:
            shrink(x)
        elif len(x) < 8:
            enlarge(x)
        else:

            print(x)
