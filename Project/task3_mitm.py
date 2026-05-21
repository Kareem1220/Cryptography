# task3_mitm.py
from task3_client import query_server
from task2_des import encryption, decryption
from tqdm import tqdm

# ——— Configuration ———
STUDENT_ID     = "1220708"
PLAINTEXT_HEX  = "0000000000000000"  # 64 bits of zero
KEY_SPACE_SIZE = 4096                # 2^12

# ——— Parity-bit helper (from before) ———
def add_parity_bits(key56_hex):
    b = bin(int(key56_hex,16))[2:].zfill(56)
    out = ""
    for i in range(0,56,7):
        block = b[i:i+7]
        parity = '0' if block.count('1')%2==0 else '1'
        out += block + parity
    return hex(int(out,2))[2:].zfill(16).upper()

def generate_weak_keys():
    for i in range(KEY_SPACE_SIZE):
        key56 = hex(i)[2:].zfill(14)
        yield add_parity_bits(key56)

# ——— Main brute-force search ———
def brute_force_2key_3des():
    print("[+] Querying server:", PLAINTEXT_HEX)
    C = query_server(STUDENT_ID, PLAINTEXT_HEX).upper()
    print("[+] Got ciphertext:", C)

    print(f"[+] Bruteforcing {KEY_SPACE_SIZE}×{KEY_SPACE_SIZE} key pairs...")
    for k1 in tqdm(generate_weak_keys(), total=KEY_SPACE_SIZE, desc="K₁ loop"):
        # First encryption with K1
        mid1 = encryption(PLAINTEXT_HEX, k1).upper()
        # Now try every K2 by decrypting the middle,
        # then encrypting again with K1 to see if you get C.
        for k2 in generate_weak_keys():
            mid2 = decryption(mid1, k2).upper()
            C_test = encryption(mid2, k1).upper()
            if C_test == C:
                print("\n🎉 Found keys!")
                print("K1:", k1)
                print("K2:", k2)
                return k1, k2

    print("❌ No keypair matched (this shouldn’t happen).")
    return None, None

if __name__=="__main__":
    k1, k2 = brute_force_2key_3des()
    if k1:
        print("✅ Attack complete.")
    else:
        print("⚠️ Attack failed.")
