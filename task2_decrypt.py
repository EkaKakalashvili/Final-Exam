# Task 2 - Step 3: Bob decrypts AES key with his RSA private key and then decrypts the file
# This allows Bob to recover Alice's original file

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes, serialization

# Load Bob's RSA private key
with open("private.pem", "rb") as f:
    private_key = serialization.load_pem_private_key(f.read(), password=None)

# Decrypt AES key
with open("aes_key_encrypted.bin", "rb") as f:
    encrypted_aes_key = f.read()

aes_key = private_key.decrypt(
    encrypted_aes_key,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

# Decrypt file
with open("encrypted_file.bin", "rb") as f:
    data = f.read()

iv = data[:16]
ciphertext = data[16:]

cipher = Cipher(algorithms.AES(aes_key), modes.CFB(iv))
decryptor = cipher.decryptor()
decrypted_message = decryptor.update(ciphertext) + decryptor.finalize()

# Save decrypted file
with open("decrypted_message.txt", "wb") as f:
    f.write(decrypted_message)

print("Decryption successful! Original file saved as decrypted_message.txt")
