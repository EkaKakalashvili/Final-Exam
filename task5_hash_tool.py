# Task 5: Hashing Tool
# Generates and verifies file hashes using SHA-256, SHA-512, and MD5

import hashlib

def compute_hash(file_path, algorithm="sha256"):
    # Compute hash of a file using chosen algorithm
    h = hashlib.new(algorithm)
    with open(file_path, "rb") as f:
        while chunk := f.read(4096):
            h.update(chunk)
    return h.hexdigest()

def verify_integrity(original_hash, file_path, algorithm="sha256"):
    # Verify file integrity by comparing with provided hash
    return original_hash == compute_hash(file_path, algorithm)

if __name__ == "__main__":
    print("Simple Hashing Tool")
    print("1) Generate hash")
    print("2) Verify hash")
    choice = input("Select option: ")

    file_path = input("Enter file path: ")
    algorithm = input("Enter algorithm (sha256/sha512/md5): ").lower()

    if choice == "1":
        print(f"{algorithm.upper()} hash:", compute_hash(file_path, algorithm))
    elif choice == "2":
        hash_to_check = input("Enter original hash: ")
        if verify_integrity(hash_to_check, file_path, algorithm):
            print("Integrity verified: Hashes match!")
        else:
            print("Integrity failed: Hash mismatch!")
