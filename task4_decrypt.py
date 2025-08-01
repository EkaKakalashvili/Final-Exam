# Task 4 - Step 5: Decrypt message using RSA private key
# Receiver recovers original message

from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes, serialization

# Load private key
with open("private_key.pem", "rb") as f:
    private_key = serialization.load_pem_private_key(f.read(), password=None)

# Load encrypted message
with open("encrypted_message.bin", "rb") as f:
    encrypted_message = f.read()

# Decrypt message
decrypted_message = private_key.decrypt(
    encrypted_message,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

# Save decrypted message
with open("decrypted_message.txt", "wb") as f:
    f.write(decrypted_message)

print("Message decrypted successfully -> decrypted_message.txt")
