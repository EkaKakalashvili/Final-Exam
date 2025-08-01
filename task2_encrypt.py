# Task 2 - Step 2: Alice encrypts her file with AES, then encrypts AES key with Bob's RSA public key
# AES is used because it's fast for file data, RSA only encrypts the small AES key

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes, serialization
import os

# Load Bob's public RSA key
with open("public.pem", "rb") as f:
    public_key = serialization.load_pem_public_key(f.read())

# Read Alice's plaintext file
with open("alice_message.txt", "rb") as f:
    plaintext = f.read()

# Generate random AES-256 key and IV
aes_key = os.urandom(32)  # 32 bytes = 256 bits
iv = os.urandom(16)       # 16 bytes IV for CFB mode

# Encrypt file content using AES
cipher = Cipher(algorithms.AES(aes_key), modes.CFB(iv))
encryptor = cipher.encryptor()
ciphertext = encryptor.update(plaintext) + encryptor.finalize()

# Save encrypted file (IV prepended for later decryption)
with open("encrypted_file.bin", "wb") as f:
    f.write(iv + ciphertext)

# Encrypt AES key using Bob's RSA public key
aes_key_encrypted = public_key.encrypt(
    aes_key,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

# Save encrypted AES key
with open("aes_key_encrypted.bin", "wb") as f:
    f.write(aes_key_encrypted)

print("File encrypted (encrypted_file.bin) and AES key secured (aes_key_encrypted.bin)")
