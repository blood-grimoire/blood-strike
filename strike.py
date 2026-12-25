#!/usr/bin/env python3
"""Blood Strike from Python — the kernel as a native library.

Loads libblood_strike.so (build: blood build --emit cdylib) and calls the
same fold/mix the Blood spells use. No Blood runtime, no subprocess: the
kernel strikes in-process.

    strike.py fold <n...>     fold a stream of u64 values from the basis
    strike.py mix <n>         mix one value
"""
import ctypes
import sys
from pathlib import Path

SO = Path(__file__).with_name("libblood_strike.so")
BASIS = 14695981039346656037

lib = ctypes.CDLL(str(SO))
lib.strike_fold.restype = ctypes.c_uint64
lib.strike_fold.argtypes = [ctypes.c_uint64, ctypes.c_uint64]
lib.strike_mix.restype = ctypes.c_uint64
lib.strike_mix.argtypes = [ctypes.c_uint64]

if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "fold":
        acc = BASIS
        for tok in sys.argv[2:]:
            acc = lib.strike_fold(acc, int(tok) & (1 << 64) - 1)
        print(acc)
    elif len(sys.argv) == 3 and sys.argv[1] == "mix":
        print(lib.strike_mix(int(sys.argv[2]) & (1 << 64) - 1))
    else:
        print(__doc__)
        sys.exit(64)
