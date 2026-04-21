# RSA Cryptography in Python

From-scratch implementation of the RSA public-key cryptographic algorithm in pure Python, without external cryptographic libraries.

## Overview

Covers the full RSA pipeline: large prime generation, key computation using Euler's totient and modular inverse, and message encryption/decryption via modular exponentiation.

## Contents

- `rsa_implementation/` - Core RSA implementation (key generation, encrypt, decrypt)
- `prime_factorization.ipynb` - Prime factorization exploration notebook

## Tech Stack

- Python (standard library only)
- Jupyter Notebook

## Setup

```bash
jupyter notebook
```

## Algorithm

1. Generate two large primes p, q
2. Compute n = p*q, phi(n) = (p-1)*(q-1)
3. Choose public exponent e, compute private exponent d = e^-1 mod phi(n)
4. Encrypt: c = m^e mod n
5. Decrypt: m = c^d mod n
