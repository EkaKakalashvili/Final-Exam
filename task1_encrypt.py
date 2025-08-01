# Task 1 - Part 2: Encrypt message with AES and protect AES key with RSA
# Here I used AES-256 for message encryption and RSA (public key) for encrypting the AES key
# This hybrid approach is common because AES is fast, RSA is secure for key exchange

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes, serialization
import os

# Load public RSA key (User A's)
with open("public_key.pem", "rb") as key_file:
    public_key = serialization.load_pem_public_key(key_file.read())

# Load the original message (User B wants to send this)
with open("message.txt", "rb") as msg_file:
    plaintext = msg_file.read()

# Generate AES key (32 bytes = 256-bit) and IV (16 bytes)
aes_key = os.urandom(32)
iv = os.urandom(16)

# Encrypt message using AES in CFB mode (stream-like, good for arbitrary sizes)
cipher = Cipher(algorithms.AES(aes_key), modes.CFB(iv))
encryptor = cipher.encryptor()
ciphertext = encryptor.update(plaintext) + encryptor.finalize()

# Save encrypted message (store IV + ciphertext together)
with open("encrypted_message.bin", "wb") as enc_file:
    enc_file.write(iv + ciphertext)

# Encrypt AES key using RSA public key
aes_key_encrypted = public_key.encrypt(
    aes_key,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

# Save encrypted AES key
with open("aes_key_encrypted.bin", "wb") as key_file:
    key_file.write(aes_key_encrypted)

print("Message encrypted (encrypted_message.bin) and AES key secured (aes_key_encrypted.bin)")
