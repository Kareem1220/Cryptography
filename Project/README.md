# Cryptography Project
## DES Implementation & Meet-in-the-Middle Attack on 2-Key Triple DES

This project is split into two tasks — a from-scratch implementation of the **DES cipher** in Python, and a **Meet-in-the-Middle (MITM) brute-force attack** against a 2-key Triple DES server.

---

## Files

| File | Description |
|---|---|
| `task2_des.py` | Full DES implementation from scratch (encryption & decryption) |
| `des_test.py` | Test suite validating DES against a known NIST test vector |
| `task3_client.py` | Client that queries a remote Triple-DES encryption server |
| `task3_mitm.py` | Meet-in-the-Middle attack to recover K1 & K2 from the server |

---

## Task 2 — DES from Scratch

A complete implementation of the **Data Encryption Standard (DES)** built entirely from scratch in Python — no crypto libraries used.

**Implemented components:**
- Initial Permutation (IP) and Final Permutation (FP)
- 16-round Feistel network
- Key schedule — PC1/PC2 permutations + 16 subkey generation with shift schedule
- Expansion permutation (32 → 48 bits)
- 8 S-Boxes for non-linear substitution
- P-Box permutation
- XOR-based round function

**Verified** against the NIST DES test vector:
```
Plaintext : 0123456789ABCDEF
Key       : 133457799BBCDFF1
Expected  : 85E813540F0AB405
```

```python
from task2_des import encryption, decryption

ct = encryption("0123456789ABCDEF", "133457799BBCDFF1")
pt = decryption(ct, "133457799BBCDFF1")
```

---

## Task 3 — Meet-in-the-Middle Attack on 2-Key 3DES

A **Meet-in-the-Middle (MITM)** attack targeting a remote server that encrypts plaintext using **2-key Triple DES**: `C = E(K1, D(K2, E(K1, P)))`.

The attack exploits a **weak key space** (only 12-bit keys → 4096 possibilities per key) to recover both K1 and K2 with a brute-force search of 4096 × 4096 = ~16 million combinations.

**Attack flow:**
1. Query the server with a known plaintext (`0000000000000000`) to get the ciphertext `C`
2. For every possible K1: compute the intermediate value `mid1 = E(K1, P)`
3. For every possible K2: decrypt `mid1` with K2, then re-encrypt with K1 and check if it matches `C`
4. When a match is found — K1 and K2 are recovered ✅

### Run the attack
```bash
pip install tqdm requests
python task3_mitm.py
```

### Query the server manually
```bash
python task3_client.py
# Enter student ID and 64-bit plaintext in hex
```

---

## Requirements

```bash
pip install requests tqdm
```

No external crypto libraries — DES is implemented from scratch.
