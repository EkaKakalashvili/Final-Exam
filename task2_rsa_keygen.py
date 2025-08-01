# Task 2 - Step 1: Generate RSA key pair for Bob
# This will be used to encrypt/decrypt the AES key when exchanging files securely

from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

# Generating 2048-bit RSA keys for Bob
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

# Save Bob's private key
with open("private.pem", "wb") as priv_file:
    priv_file.write(private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.TraditionalOpenSSL,
        encryption_algorithm=serialization.NoEncryption()
    ))

# Save Bob's public key
with open("public.pem", "wb") as pub_file:
    pub_file.write(private_key.public_key().public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    ))

print("RSA key pair generated for Bob (public.pem & private.pem)")
