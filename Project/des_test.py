from task2_des import encryption, decryption

# Known DES test vector:
pt = "0123456789ABCDEF"
key = "133457799BBCDFF1"
expected_ct = "85E813540F0AB405"

# Test encryption
ct = encryption(pt, key)
print("Encrypt Test:")
print("  Plaintext :", pt)
print("  Key       :", key)
print("  Expected  :", expected_ct)
print("  Your      :", ct)
print("  Match?    :", ct == expected_ct)

# Test decryption
pt2 = decryption(expected_ct, key)
print("\nDecrypt Test:")
print("  Ciphertext:", expected_ct)
print("  Key       :", key)
print("  Expected  :", pt)
print("  Your      :", pt2)
print("  Match?    :", pt2 == pt)
