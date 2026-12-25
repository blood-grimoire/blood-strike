<p align="center"><img src="assets/logo.png" alt="Blood Strike" width="280"></p>

# Blood Strike

**Status:** ✅ CAST — built and verified 2026-12-25
**Capabilities:** the kernel functions declare *no services at all* — a kernel that can touch nothing can be trusted anywhere.

The core kernel: the smallest, hottest, most-reused computation in the book, built to be struck a million times. Two pure functions — **fold** (xor, multiply by the FNV prime, wrap — the same heartbeat as Mark of Blood's checksum) and **mix** (a SplitMix64 finalizer that spreads bits evenly) — shipped three ways:

1. **As Blood functions** (`fold64` / `mix64`) for other spells to call
2. **As a C ABI library** (`strike_fold` / `strike_mix` in `libblood_strike.so`, header generated) for any language — `strike.py` is the Python caller
3. **As a Stdio CLI** that strikes a stream of integers in one pass: count, sum, min, max, mean, and the fold checksum over every value

One language rule the build taught, worth knowing: an `@export` function may only be invoked from `main`, a test, or the library root — so the exports are thin shells over the plain helpers everything else calls.

## Receipts (2026-12-25)

- `blood check` ok · `blood lint` 0 findings · `blood test` **3/3** (fold and mix against known vectors)
- CLI: **1,000,000 integers struck in 0.061s** including process start; output matched an independent Python implementation exactly
- ctypes: **1,000 random fold+mix pairs** through the shared library agree with Python
- Artifacts: 154K CLI binary, 67K shared library

## The law

Blood is early pre-alpha: no backward compatibility before 1.0, an ownership checker with known gaps, unaudited cryptography/TLS. Everything in this org is **laboratory work** — no keys, no payments, no production, no real secrets. Claims are only what the receipts show.
