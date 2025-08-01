# Task 1 - Part 3: Decrypt AES key with RSA private key and use it to decrypt message
# This simulates User A receiving the message and recovering the original text

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes, serialization

# Load private RSA key (User A)
with open("private_key.pem", "rb") as key_file:
    private_key = serialization.load_pem_private_key(key_file.read(), password=None)

# Decrypt AES key
with open("aes_key_encrypted.bin", "rb") as enc_key_file:
    encrypted_aes_key = enc_key_file.read()

aes_key = private_key.decrypt(
    encrypted_aes_key,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

# Decrypt message (extract IV + ciphertext first)
with open("encrypted_message.bin", "rb") as enc_file:
    data = enc_file.read()

iv = data[:16]
ciphertext = data[16:]

cipher = Cipher(algorithms.AES(aes_key), modes.CFB(iv))
decryptor = cipher.decryptor()
decrypted_message = decryptor.update(ciphertext) + decryptor.finalize()

# Save decrypted message
with open("decrypted_message.txt", "wb") as out_file:
    out_file.write(decrypted_message)

print("Decryption complete! Original message saved to decrypted_message.txt")
