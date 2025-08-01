# Task 2 - Step 4: Check file integrity using SHA-256 hashes
# Compare Alice's original file and Bob's decrypted file to ensure no tampering

import hashlib

def sha256_hash(file_path):
    with open(file_path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

# Compute hashes
original_hash = sha256_hash("alice_message.txt")
decrypted_hash = sha256_hash("decrypted_message.txt")

print("Original Hash:", original_hash)
print("Decrypted Hash:", decrypted_hash)

# Integrity check
if original_hash == decrypted_hash:
    print("Integrity Check: PASS (Files match)")
else:
    print("Integrity Check: FAIL (Files differ)")
